#!/usr/bin/env bash
# created by Cody with LLM code generation assistance

set -o pipefail

MODE=${MODE:-table}
DEBUG=${DEBUG:-0}

echo "📡 Fetching Maine public schools from NCES API..." >&2

# Fetch Maine PUBLIC schools
PUBLIC_URL="https://nces.ed.gov/opengis/rest/services/K12_School_Locations/EDGE_GEOCODE_PUBLICSCH_2324/MapServer/0/query"
PUBLIC_PARAMS="where=STFIP='23'&outFields=NCESSCH,NAME,STREET,CITY,STATE,ZIP,LAT,LON,NMCNTY,LOCALE&f=json&returnGeometry=false"

PUBLIC_JSON=$(curl -s "${PUBLIC_URL}?${PUBLIC_PARAMS}")

if ! echo "$PUBLIC_JSON" | jq empty 2>/dev/null; then
  echo "❌ Failed to fetch or parse public schools data from NCES API" >&2
  exit 1
fi

PUBLIC_COUNT=$(echo "$PUBLIC_JSON" | jq '.features | length')
echo "📦 Found $PUBLIC_COUNT public schools." >&2

# Fetch Maine PRIVATE schools
echo "📡 Fetching Maine private schools from NCES API..." >&2

PRIVATE_URL="https://nces.ed.gov/opengis/rest/services/K12_School_Locations/EDGE_GEOCODE_PRIVATESCH_2324/MapServer/0/query"
PRIVATE_PARAMS="where=STFIP='23'&outFields=NCESSCH,NAME,STREET,CITY,STATE,ZIP,LAT,LON,NMCNTY,LOCALE&f=json&returnGeometry=false"

PRIVATE_JSON=$(curl -s "${PRIVATE_URL}?${PRIVATE_PARAMS}")

if ! echo "$PRIVATE_JSON" | jq empty 2>/dev/null; then
  echo "❌ Failed to fetch or parse private schools data from NCES API" >&2
  exit 1
fi

PRIVATE_COUNT=$(echo "$PRIVATE_JSON" | jq '.features | length')
echo "📦 Found $PRIVATE_COUNT private schools." >&2

# Combine public and private schools, adding a school_type field
echo "🔗 Combining public and private schools..." >&2

SCHOOLS_JSON=$(jq -n \
  --argjson public "$PUBLIC_JSON" \
  --argjson private "$PRIVATE_JSON" \
  '{features: (
    ($public.features | map(.attributes.SCHOOL_TYPE = "Public")) +
    ($private.features | map(.attributes.SCHOOL_TYPE = "Private"))
  )}')

SCHOOL_COUNT=$(echo "$SCHOOLS_JSON" | jq '.features | length')
echo "📦 Total: $SCHOOL_COUNT schools in Maine." >&2
echo >&2

if [ "$SCHOOL_COUNT" -lt 1 ]; then
  echo "❌ No schools found in API responses." >&2
  exit 1
fi

# Fetch ALL Maine tract-level demographics in ONE API call
echo "📡 Fetching all Maine census tract demographics..." >&2

ACS_URL="https://api.census.gov/data/2023/acs/acs5/profile?get=NAME,DP03_0062E,DP03_0119PE,DP03_0128PE,DP05_0037E,DP05_0038E,DP05_0071E,DP02_0068PE,DP05_0018E,DP05_0001E&for=tract:*&in=state:23"
ACS_DATA=$(curl -s "$ACS_URL")

if ! echo "$ACS_DATA" | jq empty 2>/dev/null; then
  echo "❌ Failed to fetch ACS data" >&2
  exit 1
fi

TRACT_COUNT=$(echo "$ACS_DATA" | jq 'length - 1')
echo "📦 Fetched demographics for $TRACT_COUNT census tracts." >&2
echo >&2

# Build a lookup map: GEOID -> demographics JSON
ACS_LOOKUP=$(mktemp /tmp/acs_lookup.XXXXXX)

echo "$ACS_DATA" | jq -r '
  .[1:] | .[] | 
  "GEOID_\(.[10])\(.[11])\(.[12])=\(. | @json)"
' > "$ACS_LOOKUP"

if [ "$DEBUG" -eq 1 ]; then
  echo "🧾 Sample ACS lookup entries:" >&2
  head -5 "$ACS_LOOKUP" >&2
fi

# Temp files for batch geocoder
BATCH_INPUT=$(mktemp /tmp/census_batch_input.XXXXXX)
BATCH_CSV="${BATCH_INPUT}.csv"
BATCH_OUTPUT=$(mktemp /tmp/census_batch_output.XXXXXX)
SCHOOLS_TSV=$(mktemp /tmp/schools_data.XXXXXX)

# Extract school data to TSV, including school_type
echo "$SCHOOLS_JSON" | jq -r '.features[].attributes | [.NAME, .STREET, .CITY, .STATE, .ZIP, .SCHOOL_TYPE] | @tsv' > "$SCHOOLS_TSV"

# Build batch geocoder input
ROW_INDEX=0
while IFS=$'\t' read -r NAME STREET CITY STATE_ABBR ZIP SCHOOL_TYPE; do
  if [ -z "$STREET" ] || [ -z "$CITY" ] || [ -z "$STATE_ABBR" ] || [ "$STREET" = "null" ] || [ "$CITY" = "null" ]; then
    continue
  fi

  ROW_INDEX=$((ROW_INDEX + 1))
  echo "$ROW_INDEX,$STREET,$CITY,$STATE_ABBR,$ZIP" >> "$BATCH_INPUT"
done < "$SCHOOLS_TSV"

echo "📝 Built batch geocoder input with $ROW_INDEX schools" >&2

cp "$BATCH_INPUT" "$BATCH_CSV"

# Call Census batch geocoder
echo "📡 Calling Census batch geocoder for $ROW_INDEX addresses..." >&2

curl -s \
  --form "addressFile=@${BATCH_CSV};type=text/csv" \
  --form benchmark=Public_AR_Current \
  --form vintage=Current_Current \
  "https://geocoding.geo.census.gov/geocoder/geographies/addressbatch" \
  --output "$BATCH_OUTPUT"

if head -c 15 "$BATCH_OUTPUT" | grep -qi "<html"; then
  echo "❌ Batch geocoder returned an HTML error page" >&2
  exit 1
fi

echo "✅ Geocoding complete. Matching schools to demographics..." >&2
echo >&2

# CSV header - added school_type column
echo "address,school_type,state,county,tract,block,geoid,income,poverty_total,poverty_below,poverty_rate,unemployment,white,black,hispanic,bachelors,median_age"

MATCHED=0
UNMATCHED=0

exec 3< "$BATCH_OUTPUT"
while IFS= read -r LINE <&3 || [ -n "$LINE" ]; do
  if [ -z "$LINE" ]; then
    continue
  fi

  REC_ID=$(echo "$LINE" | awk -F',' '{print $1}' | tr -d '"')
  MATCH_TYPE=$(echo "$LINE" | awk -F',' '{print $4}' | tr -d '"')
  STATE=$(echo "$LINE" | awk -F',' '{print $(NF-3)}' | tr -d '"')
  COUNTY=$(echo "$LINE" | awk -F',' '{print $(NF-2)}' | tr -d '"')
  TRACT=$(echo "$LINE" | awk -F',' '{print $(NF-1)}' | tr -d '"')
  BLOCK=$(echo "$LINE" | awk -F',' '{print $NF}' | tr -d '"')

  # Get school info including school_type
  SCHOOL_LINE=$(sed -n "${REC_ID}p" "$SCHOOLS_TSV")
  IFS=$'\t' read -r NAME STREET CITY STATE_IN ZIP SCHOOL_TYPE <<< "$SCHOOL_LINE"
  ORIG_ADDR="$NAME - $STREET, $CITY, $STATE_IN $ZIP"

  # Handle no match
  if [ "$MATCH_TYPE" = "No_Match" ] || [ -z "$STATE" ] || [ -z "$COUNTY" ] || [ -z "$TRACT" ]; then
    echo "\"$ORIG_ADDR\",$SCHOOL_TYPE,$STATE,$COUNTY,$TRACT,$BLOCK,,,,,,,,,,,,"
    UNMATCHED=$((UNMATCHED + 1))
    continue
  fi

  GEOID="${STATE}${COUNTY}${TRACT}"

  # Look up demographics from pre-fetched data
  LOOKUP_KEY="GEOID_${GEOID}="
  DEMO_LINE=$(grep "^${LOOKUP_KEY}" "$ACS_LOOKUP" | head -1 | sed "s/^${LOOKUP_KEY}//")

  if [ -z "$DEMO_LINE" ]; then
    if [ "$DEBUG" -eq 1 ]; then
      echo "  ⚠️  No demographics found for GEOID: $GEOID" >&2
    fi
    echo "\"$ORIG_ADDR\",$SCHOOL_TYPE,$STATE,$COUNTY,$TRACT,$BLOCK,$GEOID,,,,,,,,,,"
    UNMATCHED=$((UNMATCHED + 1))
    continue
  fi

  # Parse demographics JSON
  INCOME=$(echo "$DEMO_LINE" | jq -r '.[1]')
  POV_RATE=$(echo "$DEMO_LINE" | jq -r '.[2]')
  UNEMPLOYMENT=$(echo "$DEMO_LINE" | jq -r '.[3]')
  RACE_WHITE=$(echo "$DEMO_LINE" | jq -r '.[4]')
  RACE_BLACK=$(echo "$DEMO_LINE" | jq -r '.[5]')
  HISPANIC=$(echo "$DEMO_LINE" | jq -r '.[6]')
  EDUC_BACHELORS=$(echo "$DEMO_LINE" | jq -r '.[7]')
  MEDIAN_AGE=$(echo "$DEMO_LINE" | jq -r '.[8]')
  POP_TOTAL=$(echo "$DEMO_LINE" | jq -r '.[9]')

  # Calculate poverty counts
  if [ -z "$POP_TOTAL" ] || [ "$POP_TOTAL" = "null" ] || [ "$POP_TOTAL" = "0" ] || [ -z "$POV_RATE" ] || [ "$POV_RATE" = "null" ]; then
    POVERTY_TOTAL="$POP_TOTAL"
    POVERTY_BELOW=""
  else
    POVERTY_TOTAL="$POP_TOTAL"
    POVERTY_BELOW=$(echo "scale=0; ($POV_RATE * $POP_TOTAL) / 100" | bc)
  fi

  echo "\"$ORIG_ADDR\",$SCHOOL_TYPE,$STATE,$COUNTY,$TRACT,$BLOCK,$GEOID,$INCOME,$POVERTY_TOTAL,$POVERTY_BELOW,$POV_RATE,$UNEMPLOYMENT,$RACE_WHITE,$RACE_BLACK,$HISPANIC,$EDUC_BACHELORS,$MEDIAN_AGE"
  MATCHED=$((MATCHED + 1))

done

echo "🎉 Done! Matched $MATCHED schools ($PUBLIC_COUNT public + $PRIVATE_COUNT private), $UNMATCHED unmatched." >&2
echo "🗑  Temp files can be deleted: $BATCH_INPUT, $BATCH_CSV, $BATCH_OUTPUT, $SCHOOLS_TSV, $ACS_LOOKUP" >&2