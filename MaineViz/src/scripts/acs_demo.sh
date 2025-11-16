#!/usr/bin/env bash

set -o pipefail

INPUT_FILE=${1:-addresses.csv}     # CSV: street,city,state,zip
OUTPUT_FILE="demographics_output.csv"
MODE=${MODE:-table}                # MODE=json or table
LEVEL=${LEVEL:-tract}              # LEVEL=tract or block-group
DEBUG=${DEBUG:-0}                  # DEBUG=1 to print raw JSON

echo "📁 Input: $INPUT_FILE"
echo "📄 Output: $OUTPUT_FILE"
echo "🧭 Geo Level: $LEVEL"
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

# CSV header for output
echo "address,state,county,tract,block_group,geoid,income,poverty_total,poverty_below,poverty_rate,unemployment,white,black,hispanic,bachelors,median_age" > "$OUTPUT_FILE"

ROW_INDEX=0

# Open the input file on FD 3
exec 3< "$INPUT_FILE"

# Read and discard header line (street,city,state,zip)
IFS=, read -r HEADER_STREET HEADER_CITY HEADER_STATE HEADER_ZIP <&3 || {
  echo "❌ Failed to read header from $INPUT_FILE"
  exit 1
}

# Read each remaining line; the || condition ensures we still process
# a last line even if there is no trailing newline at EOF.
while IFS=, read -r STREET CITY STATE_ABBR ZIP <&3 || [ -n "$STREET$CITY$STATE_ABBR$ZIP" ]; do
  # Skip completely empty lines
  if [ -z "$STREET$CITY$STATE_ABBR$ZIP" ]; then
    continue
  fi

  ROW_INDEX=$((ROW_INDEX + 1))

  echo "────────────────────────────────────────────"
  echo "📄 CSV row $ROW_INDEX"
  echo "   STREET='$STREET'"
  echo "   CITY='$CITY'"
  echo "   STATE_ABBR='$STATE_ABBR'"
  echo "   ZIP='$ZIP'"

  echo "🔎 Geocoding: $STREET, $CITY, $STATE_ABBR $ZIP"

  # Build address for the geocoder
  ADDR_STREET=$(echo "$STREET" | tr ' ' '+')
  ADDR_CITY=$(echo "$CITY" | tr ' ' '+')
  ADDR="$ADDR_STREET&city=$ADDR_CITY&state=$STATE_ABBR&zip=$ZIP"

  GEO=$(curl -s "https://geocoding.geo.census.gov/geocoder/geographies/address?street=$ADDR&benchmark=Public_AR_Current&vintage=Current_Current&format=json")

  if [ "$DEBUG" -eq 1 ]; then
    echo "🧾 Raw geocoder response:"
    echo "$GEO"
  fi

  # Check if there are any addressMatches at all
  MATCH_COUNT=$(echo "$GEO" | jq '.result.addressMatches | length' 2>/dev/null || echo 0)
  if [ "$MATCH_COUNT" -eq 0 ]; then
    echo "  ❌ No geocode matches returned for this address. Skipping."
    echo "\"$STREET, $CITY, $STATE_ABBR $ZIP\",,,,,,,,,,,,,,,," >> "$OUTPUT_FILE"
    echo
    continue
  fi

  STATE=$(echo "$GEO" | jq -r '.result.addressMatches[0].geographies["Census Tracts"][0].STATE // empty')
  COUNTY=$(echo "$GEO" | jq -r '.result.addressMatches[0].geographies["Census Tracts"][0].COUNTY // empty')
  TRACT=$(echo "$GEO" | jq -r '.result.addressMatches[0].geographies["Census Tracts"][0].TRACT // empty')
  BLOCK=$(echo "$GEO" | jq -r '.result.addressMatches[0].geographies["Block Groups"][0].BLKGRP // empty')
  MATCHED=$(echo "$GEO" | jq -r '.result.addressMatches[0].matchedAddress // empty')

  if [ -z "$STATE" ] || [ -z "$COUNTY" ] || [ -z "$TRACT" ]; then
    echo "  ❌ Geocoder returned a match, but no Census Tract geography."
    echo "     (STATE='$STATE', COUNTY='$COUNTY', TRACT='$TRACT')"
    echo "\"$STREET, $CITY, $STATE_ABBR $ZIP\",,,,,,,,,,,,,,,," >> "$OUTPUT_FILE"
    echo
    continue
  fi

  GEOID="${STATE}${COUNTY}${TRACT}"

  echo "➡️  Address matched: $MATCHED"
  echo "➡️  FIPS: State=$STATE County=$COUNTY Tract=$TRACT BlockGroup=${BLOCK:-'(none)'}"
  echo "➡️  GEOID: $GEOID"
  echo

  # Build geography filter for ACS
  if [ "$LEVEL" = "block-group" ]; then
    if [ -z "$BLOCK" ]; then
      echo "  ⚠️ No block group info; falling back to tract-level."
      GEO_FILTER="tract:$TRACT&in=state:$STATE%20county:$COUNTY"
    else
      GEO_FILTER="block group:$BLOCK&in=state:$STATE%20county:$COUNTY%20tract:$TRACT"
    fi
  else
    GEO_FILTER="tract:$TRACT&in=state:$STATE%20county:$COUNTY"
  fi

  # ACS profile dataset – all DPxx_xxxx variables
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
    echo "\"$MATCHED\",$STATE,$COUNTY,$TRACT,$BLOCK,$GEOID,,,,,,,,,,," >> "$OUTPUT_FILE"
    echo
    continue
  fi

  # Ensure we have at least header + one data row
  ACS_ROWS=$(echo "$ACS" | jq 'length' 2>/dev/null || echo 0)
  if [ "$ACS_ROWS" -lt 2 ]; then
    echo "  ❌ ACS returned no data rows for this geography."
    echo "\"$MATCHED\",$STATE,$COUNTY,$TRACT,$BLOCK,$GEOID,,,,,,,,,,," >> "$OUTPUT_FILE"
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
       --arg address "$MATCHED" \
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
       '{address:$address, state:$state, county:$county, tract:$tract, block_group:$block, geoid:$geoid, median_income:$income, poverty:{total:$poverty_total, below:$poverty_below, rate:$poverty_rate}, unemployment:$unemployment, race:{white:$white, black:$black, hispanic:$hispanic}, education_bachelors_pct:$bachelors, median_age:$median_age}'
  fi

  echo "\"$MATCHED\",$STATE,$COUNTY,$TRACT,$BLOCK,$GEOID,$INCOME,$POVERTY_TOTAL,$POVERTY_BELOW,$POV_RATE,$UNEMPLOYMENT,$RACE_WHITE,$RACE_BLACK,$HISPANIC,$EDUC_BACHELORS,$MEDIAN_AGE" >> "$OUTPUT_FILE"
  echo "  ✅ Success. Row written."
  echo

done

echo "🎉 Done."
echo "📄 Output saved to $OUTPUT_FILE"
