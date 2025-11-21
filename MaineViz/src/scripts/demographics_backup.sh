#!/usr/bin/env bash
# created by Cody with LLM code generation assistance

set -o pipefail

MODE=${MODE:-table}                # MODE=json or table
DEBUG=${DEBUG:-0}                  # DEBUG=1 to print raw output

echo "📡 Fetching Maine school data from NCES API..." >&2

# Fetch Maine schools from NCES API
NCES_URL="https://nces.ed.gov/opengis/rest/services/K12_School_Locations/EDGE_GEOCODE_PUBLICSCH_2324/MapServer/0/query"
NCES_PARAMS="where=STFIP='23'&outFields=NCESSCH,NAME,STREET,CITY,STATE,ZIP,LAT,LON,NMCNTY,LOCALE&f=json&returnGeometry=false"

SCHOOLS_JSON=$(curl -s "${NCES_URL}?${NCES_PARAMS}")

# Check if we got valid JSON
if ! echo "$SCHOOLS_JSON" | jq empty 2>/dev/null; then
  echo "❌ Failed to fetch or parse schools data from NCES API" >&2
  exit 1
fi

# Count schools
SCHOOL_COUNT=$(echo "$SCHOOLS_JSON" | jq '.features | length')
echo "📦 Found $SCHOOL_COUNT schools in Maine." >&2
echo >&2

if [ "$SCHOOL_COUNT" -lt 1 ]; then
  echo "❌ No schools found in API response." >&2
  exit 1
fi

echo "🧭 Geo Level: tract (ACS will use tract-level)" >&2
echo "🎛 Mode: $MODE" >&2
echo >&2

# CSV header - output to stdout
echo "address,state,county,tract,block,geoid,income,poverty_total,poverty_below,poverty_rate,unemployment,white,black,hispanic,bachelors,median_age"

# Temp files for batch geocoder
BATCH_INPUT=$(mktemp /tmp/census_batch_input.XXXXXX)
BATCH_CSV="${BATCH_INPUT}.csv"
BATCH_OUTPUT=$(mktemp /tmp/census_batch_output.XXXXXX)
SCHOOLS_TSV=$(mktemp /tmp/schools_data.XXXXXX)

# Extract school data to TSV file for easier processing
echo "$SCHOOLS_JSON" | jq -r '.features[].attributes | [.NAME, .STREET, .CITY, .STATE, .ZIP] | @tsv' > "$SCHOOLS_TSV"

# Build batch input and track school info
ROW_INDEX=0
while IFS=$'\t' read -r NAME STREET CITY STATE_ABBR ZIP; do
  # Skip if missing critical address components
  if [ -z "$STREET" ] || [ -z "$CITY" ] || [ -z "$STATE_ABBR" ] || [ "$STREET" = "null" ] || [ "$CITY" = "null" ]; then
    echo "  ⚠️  Skipping school with incomplete address: $NAME" >&2
    continue
  fi

  ROW_INDEX=$((ROW_INDEX + 1))
  
  # Batch format: Unique ID, Street address, City, State, ZIP
  echo "$ROW_INDEX,$STREET,$CITY,$STATE_ABBR,$ZIP" >> "$BATCH_INPUT"
done < "$SCHOOLS_TSV"

if [ "$ROW_INDEX" -lt 1 ]; then
  echo "❌ No valid addresses extracted from schools data." >&2
  exit 1
fi

# Copy to a .csv filename so Census is happy about extension/type
cp "$BATCH_INPUT" "$BATCH_CSV"

echo "📝 Built batch geocoder input with $ROW_INDEX record(s): $BATCH_CSV" >&2
echo >&2

# Call Census batch geocoder (geographies)
echo "📡 Calling Census batch geocoder for $ROW_INDEX address(es)..." >&2

curl -s \
  --form "addressFile=@${BATCH_CSV};type=text/csv" \
  --form benchmark=Public_AR_Current \
  --form vintage=Current_Current \
  "https://geocoding.geo.census.gov/geocoder/geographies/addressbatch" \
  --output "$BATCH_OUTPUT"

# If the batch output looks like HTML, it's an error page
if head -c 15 "$BATCH_OUTPUT" | grep -qi "<html"; then
  echo "❌ Batch geocoder returned an HTML error page instead of CSV:" >&2
  cat "$BATCH_OUTPUT" >&2
  echo >&2
  exit 1
fi

if [ "$DEBUG" -eq 1 ]; then
  echo "🧾 Raw batch geocoder output:" >&2
  cat "$BATCH_OUTPUT" >&2
  echo >&2
fi

GEOCODE_ROWS=0
exec 3< "$BATCH_OUTPUT"

while IFS= read -r LINE <&3 || [ -n "$LINE" ]; do
  # Skip empty lines
  if [ -z "$LINE" ]; then
    continue
  fi

  GEOCODE_ROWS=$((GEOCODE_ROWS + 1))

  # First field is Record ID (may be quoted)
  REC_ID=$(echo "$LINE" | awk -F',' '{print $1}' | tr -d '"')

  # 4th field is Match Type (may be quoted)
  MATCH_TYPE=$(echo "$LINE" | awk -F',' '{print $4}' | tr -d '"')

  # Last four fields: State, County, Tract, Block (may be quoted)
  STATE=$(echo "$LINE" | awk -F',' '{print $(NF-3)}' | tr -d '"')
  COUNTY=$(echo "$LINE" | awk -F',' '{print $(NF-2)}' | tr -d '"')
  TRACT=$(echo "$LINE" | awk -F',' '{print $(NF-1)}' | tr -d '"')
  BLOCK=$(echo "$LINE" | awk -F',' '{print $NF}'     | tr -d '"')

  # Get the original school data by line number from TSV
  SCHOOL_LINE=$(sed -n "${REC_ID}p" "$SCHOOLS_TSV")
  IFS=$'\t' read -r NAME STREET CITY STATE_IN ZIP <<< "$SCHOOL_LINE"
  
  ORIG_ADDR="$NAME - $STREET, $CITY, $STATE_IN $ZIP"

  echo "────────────────────────────────────────────" >&2
  echo "📄 Batch row $GEOCODE_ROWS (ID=$REC_ID)" >&2
  echo "   School: $NAME" >&2
  echo "   Address: $STREET, $CITY, $STATE_IN $ZIP" >&2
  echo "   Match type: $MATCH_TYPE" >&2
  echo "   Geographies: STATE='$STATE' COUNTY='$COUNTY' TRACT='$TRACT' BLOCK='$BLOCK'" >&2

  # Handle no match / bad geography
  if [ "$MATCH_TYPE" = "No_Match" ] || [ -z "$STATE" ] || [ -z "$COUNTY" ] || [ -z "$TRACT" ]; then
    echo "  ❌ No usable geocode / tract for this address. Skipping ACS." >&2
    echo "\"$ORIG_ADDR\",$STATE,$COUNTY,$TRACT,$BLOCK,,,$(printf ',%.0s' {1..8})"
    echo >&2
    continue
  fi

  GEOID="${STATE}${COUNTY}${TRACT}"
  echo "➡️  FIPS: State=$STATE County=$COUNTY Tract=$TRACT Block=$BLOCK" >&2
  echo "➡️  GEOID: $GEOID" >&2
  echo >&2

  # ACS: use tract-level geography
  GEO_FILTER="tract:$TRACT&in=state:$STATE%20county:$COUNTY"

  # ACS profile dataset – DPxx_xxxx variables
  ACS_URL="https://api.census.gov/data/2023/acs/acs5/profile?get=NAME,DP03_0062E,DP03_0119PE,DP03_0128PE,DP05_0037E,DP05_0038E,DP05_0071E,DP02_0067PE,DP05_0017E,DP05_0001E&for=$GEO_FILTER"
  ACS=$(curl -s "$ACS_URL")

  if [ "$DEBUG" -eq 1 ]; then
    echo "🧾 ACS URL:" >&2
    echo "$ACS_URL" >&2
    echo "🧾 Raw ACS response:" >&2
    echo "$ACS" >&2
  fi

  # If ACS returns an error string (not JSON), log and skip
  if echo "$ACS" | grep -q "^error:" ; then
    echo "  ❌ ACS error for this geography: $ACS" >&2
    echo "\"$ORIG_ADDR\",$STATE,$COUNTY,$TRACT,$BLOCK,$GEOID,,,,,,,,,,"
    echo >&2
    continue
  fi

  # Ensure we have at least header + one data row
  ACS_ROWS=$(echo "$ACS" | jq 'length' 2>/dev/null || echo 0)
  if [ "$ACS_ROWS" -lt 2 ]; then
    echo "  ❌ ACS returned no data rows for this geography." >&2
    echo "\"$ORIG_ADDR\",$STATE,$COUNTY,$TRACT,$BLOCK,$GEOID,,,,,,,,,,"
    echo >&2
    continue
  fi

  NAME_ACS=$(echo "$ACS" | jq -r '.[1][0]')
  INCOME=$(echo "$ACS" | jq -r '.[1][1]')
  POV_RATE=$(echo "$ACS" | jq -r '.[1][2]')
  UNEMPLOYMENT=$(echo "$ACS" | jq -r '.[1][3]')
  RACE_WHITE=$(echo "$ACS" | jq -r '.[1][4]')
  RACE_BLACK=$(echo "$ACS" | jq -r '.[1][5]')
  HISPANIC=$(echo "$ACS" | jq -r '.[1][6]')
  EDUC_BACHELORS=$(echo "$ACS" | jq -r '.[1][7]')
  MEDIAN_AGE=$(echo "$ACS" | jq -r '.[1][8]')
  POP_TOTAL=$(echo "$ACS" | jq -r '.[1][9]')

  # Poverty totals derived from rate * total population
  if [ -z "$POP_TOTAL" ] || [ "$POP_TOTAL" = "null" ] || [ "$POP_TOTAL" = "0" ] || [ -z "$POV_RATE" ] || [ "$POV_RATE" = "null" ]; then
    POVERTY_TOTAL="$POP_TOTAL"
    POVERTY_BELOW=""
  else
    POVERTY_TOTAL="$POP_TOTAL"
    POVERTY_BELOW=$(echo "scale=0; ($POV_RATE * $POP_TOTAL) / 100" | bc)
  fi

  # Output data row to stdout
  echo "\"$ORIG_ADDR\",$STATE,$COUNTY,$TRACT,$BLOCK,$GEOID,$INCOME,$POVERTY_TOTAL,$POVERTY_BELOW,$POV_RATE,$UNEMPLOYMENT,$RACE_WHITE,$RACE_BLACK,$HISPANIC,$EDUC_BACHELORS,$MEDIAN_AGE"
  echo "  ✅ Success. Row written." >&2
  echo >&2

done

echo "🎉 Done processing $GEOCODE_ROWS addresses." >&2
echo "🗑  Temp files: $BATCH_INPUT , $BATCH_CSV , $BATCH_OUTPUT , $SCHOOLS_TSV (you can delete these)" >&2