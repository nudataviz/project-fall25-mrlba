#!/usr/bin/env bash
# created by Cody with LLM code generation assistance

set -o pipefail

INPUT_FILE=${1:-addresses.csv}     # CSV: street,city,state,zip
OUTPUT_FILE="demographics_output.csv"
MODE=${MODE:-table}                # MODE=json or table
DEBUG=${DEBUG:-0}                  # DEBUG=1 to print raw output

echo "📁 Input: $INPUT_FILE"
echo "📄 Output: $OUTPUT_FILE"
echo "🧭 Geo Level: tract (ACS will use tract-level)"
echo "🎛 Mode: $MODE"
echo

if [ ! -f "$INPUT_FILE" ]; then
  echo "❌ Input file not found: $INPUT_FILE"
  exit 1
fi

# Count non-empty data rows (excluding header)
ADDRESS_ROWS=$(awk 'NR>1 && NF>0 {c++} END{print c+0}' "$INPUT_FILE")

if [ "$ADDRESS_ROWS" -lt 1 ]; then
  echo "❌ No address rows found in $INPUT_FILE (header only or empty)."
  echo "   Expected at least one line like: street,city,state,zip"
  exit 1
fi

echo "📦 Found $ADDRESS_ROWS address row(s)."

# CSV header for output (truncate file)
echo "address,state,county,tract,block,geoid,income,poverty_total,poverty_below,poverty_rate,unemployment,white,black,hispanic,bachelors,median_age" > "$OUTPUT_FILE"

# Temp files for batch geocoder (keep these in /tmp)
BATCH_INPUT=$(mktemp /tmp/census_batch_input.XXXXXX)
BATCH_CSV="${BATCH_INPUT}.csv"
BATCH_OUTPUT=$(mktemp /tmp/census_batch_output.XXXXXX)

# Arrays to keep original addresses by index (1-based)
declare -a ADDR_STREET
declare -a ADDR_CITY
declare -a ADDR_STATE
declare -a ADDR_ZIP

ROW_INDEX=0

# Build batch input file: UniqueID, Street, City, State, ZIP (no header)
{
  # Read and discard header
  IFS=, read -r HEADER_STREET HEADER_CITY HEADER_STATE HEADER_ZIP

  # Read each address line
  while IFS=, read -r STREET CITY STATE_ABBR ZIP; do
    # Skip completely empty lines
    if [ -z "$STREET$CITY$STATE_ABBR$ZIP" ]; then
      continue
    fi

    ROW_INDEX=$((ROW_INDEX + 1))
    ADDR_STREET[$ROW_INDEX]="$STREET"
    ADDR_CITY[$ROW_INDEX]="$CITY"
    ADDR_STATE[$ROW_INDEX]="$STATE_ABBR"
    ADDR_ZIP[$ROW_INDEX]="$ZIP"

    # Batch format: Unique ID, Street address, City, State, ZIP
    echo "$ROW_INDEX,$STREET,$CITY,$STATE_ABBR,$ZIP" >> "$BATCH_INPUT"

  done
} < "$INPUT_FILE"

# If somehow no batch records were built, bail
if [ "$ROW_INDEX" -lt 1 ]; then
  echo "❌ No usable address rows were written to batch input. Check $INPUT_FILE formatting."
  echo "   (You may have only a header or blank lines.)"
  exit 1
fi

# Copy to a .csv filename so Census is happy about extension/type
cp "$BATCH_INPUT" "$BATCH_CSV" || {
  echo "❌ Failed to copy batch input to CSV path: $BATCH_CSV"
  exit 1
}

if [ "$DEBUG" -eq 1 ]; then
  echo "🧾 Batch input file ($BATCH_CSV):"
  cat "$BATCH_CSV"
  echo
fi

echo "📝 Built batch geocoder input with $ROW_INDEX record(s): $BATCH_CSV"
echo

# Call Census batch geocoder (geographies)
echo "📡 Calling Census batch geocoder for $ROW_INDEX address(es)..."

curl -s \
  --form "addressFile=@${BATCH_CSV};type=text/csv" \
  --form benchmark=Public_AR_Current \
  --form vintage=Current_Current \
  "https://geocoding.geo.census.gov/geocoder/geographies/addressbatch" \
  --output "$BATCH_OUTPUT"

# Check for empty response
if [ ! -s "$BATCH_OUTPUT" ]; then
  echo "❌ Batch geocoder returned an EMPTY response. No bytes in $BATCH_OUTPUT."
  echo "   Possible causes: network problem, Census server issue, or malformed batch CSV."
  if [ "$DEBUG" -eq 1 ]; then
    echo "🧾 Batch input that was sent:"
    cat "$BATCH_CSV"
  fi
  exit 1
fi

# If the batch output looks like HTML or an error page, show and bail
if grep -qiE "<html|<body|<p>Malformed input file|error" "$BATCH_OUTPUT"; then
  echo "❌ Batch geocoder returned an error page or non-CSV response:"
  cat "$BATCH_OUTPUT"
  echo
  exit 1
fi

if [ "$DEBUG" -eq 1 ]; then
  echo "🧾 Raw batch geocoder output:"
  cat "$BATCH_OUTPUT"
  echo
fi

# Process the batch geocoder output.
# Per docs, each row has:
# Record ID, Input Address, TIGER Match Indicator, Match Type, TIGER Output Address,
# X, Y, Tigerline ID, Tigerline Side, State, County, Tract, Block
#
# We rely on:
#   - Record ID (col 1) --> maps back to our arrays
#   - State, County, Tract, Block (last 4 columns)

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

  # Map back to original address by ID
  IDX=$REC_ID
  STREET="${ADDR_STREET[$IDX]}"
  CITY="${ADDR_CITY[$IDX]}"
  STATE_IN="${ADDR_STATE[$IDX]}"
  ZIP="${ADDR_ZIP[$IDX]}"
  ORIG_ADDR="$STREET, $CITY, $STATE_IN $ZIP"

  echo "────────────────────────────────────────────"
  echo "📄 Batch row $GEOCODE_ROWS (ID=$REC_ID)"
  echo "   Original: $ORIG_ADDR"
  echo "   Match type: $MATCH_TYPE"
  echo "   Geographies: STATE='$STATE' COUNTY='$COUNTY' TRACT='$TRACT' BLOCK='$BLOCK'"

  # Handle no match / bad geography
  if [ "$MATCH_TYPE" = "No_Match" ] || [ -z "$STATE" ] || [ -z "$COUNTY" ] || [ -z "$TRACT" ]; then
    echo "  ❌ No usable geocode / tract for this address. Skipping ACS."
    echo "\"$ORIG_ADDR\",$STATE,$COUNTY,$TRACT,$BLOCK,,,$(printf ',%.0s' {1..8})" >> "$OUTPUT_FILE"
    echo
    continue
  fi

  GEOID="${STATE}${COUNTY}${TRACT}"
  echo "➡️  FIPS: State=$STATE County=$COUNTY Tract=$TRACT Block=$BLOCK"
  echo "➡️  GEOID: $GEOID"
  echo

  # ACS: use tract-level geography
  GEO_FILTER="tract:$TRACT&in=state:$STATE%20county:$COUNTY"

  # ACS profile dataset – DPxx_xxxx variables
  ACS_URL="https://api.census.gov/data/2023/acs/acs5/profile?get=NAME,DP03_0062E,DP03_0119PE,DP03_0128PE,DP05_0037E,DP05_0038E,DP05_0071E,DP02_0067PE,DP05_0017E,DP05_0001E&for=$GEO_FILTER"
  ACS=$(curl -s "$ACS_URL")

  if [ "$DEBUG" -eq 1 ]; then
    echo "🧾 ACS URL:"
    echo "$ACS_URL"
    echo "🧾 Raw ACS response:"
    echo "$ACS"
  fi

  # If ACS returns an error string (not JSON), log and skip
  if echo "$ACS" | grep -q "^error:" ; then
    echo "  ❌ ACS error for this geography: $ACS"
    echo "\"$ORIG_ADDR\",$STATE,$COUNTY,$TRACT,$BLOCK,$GEOID,,,,,,,,,,," >> "$OUTPUT_FILE"
    echo
    continue
  fi

  # Ensure we have at least header + one data row
  ACS_ROWS=$(echo "$ACS" | jq 'length' 2>/dev/null || echo 0)
  if [ "$ACS_ROWS" -lt 2 ]; then
    echo "  ❌ ACS returned no data rows for this geography."
    echo "\"$ORIG_ADDR\",$STATE,$COUNTY,$TRACT,$BLOCK,$GEOID,,,,,,,,,,," >> "$OUTPUT_FILE"
    echo
    continue
  fi

  NAME=$(echo "$ACS" | jq -r '.[1][0]')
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

  if [ "$MODE" = "json" ]; then
    jq -n \
       --arg address "$ORIG_ADDR" \
       --arg state "$STATE" \
       --arg county "$COUNTY" \
       --arg tract "$TRACT" \
       --arg block "$BLOCK" \
       --arg geoid "$GEOID" \
       --arg income "$INCOME" \
       --arg poverty_total "$POVERTY_TOTAL" \
       --arg poverty_below "$POVERTY_BELOW" \
       --arg poverty_rate "$POV_RATE" \
       --arg unemployment "$UNEMPLOYMENT" \
       --arg white "$RACE_WHITE" \
       --arg black "$RACE_BLACK" \
       --arg hispanic "$HISPANIC" \
       --arg bachelors "$EDUC_BACHELORS" \
       --arg median_age "$MEDIAN_AGE" \
       '{address:$address, state:$state, county:$county, tract:$tract, block:$block, geoid:$geoid, median_income:$income, poverty:{total:$poverty_total, below:$poverty_below, rate:$poverty_rate}, unemployment:$unemployment, race:{white:$white, black:$black, hispanic:$hispanic}, education_bachelors_pct:$bachelors, median_age:$median_age}'
  fi

  echo "\"$ORIG_ADDR\",$STATE,$COUNTY,$TRACT,$BLOCK,$GEOID,$INCOME,$POVERTY_TOTAL,$POVERTY_BELOW,$POV_RATE,$UNEMPLOYMENT,$RACE_WHITE,$RACE_BLACK,$HISPANIC,$EDUC_BACHELORS,$MEDIAN_AGE" >> "$OUTPUT_FILE"
  echo "  ✅ Success. Row written."
  echo

done

echo "🎉 Done."
echo "📄 Output saved to $OUTPUT_FILE"
echo "🗑  Temp files: $BATCH_INPUT , $BATCH_CSV , $BATCH_OUTPUT (you can delete these)"
