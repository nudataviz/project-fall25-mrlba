#!/usr/bin/env bash

echo "🔍 Let's try broader queries and check data file options..." >&2
echo >&2

# Try ADMINDATA with just one record, no filter
echo "Testing ADMINDATA with no state filter..." >&2
ADMIN_URL="https://nces.ed.gov/opengis/rest/services/K12_School_Locations/EDGE_ADMINDATA_PUBLICSCH_2223/MapServer/0/query"
ADMIN_RESULT=$(curl -s "${ADMIN_URL}?where=1=1&outFields=*&f=json&returnGeometry=false&resultRecordCount=1")

if echo "$ADMIN_RESULT" | jq -e '.features[0]' > /dev/null 2>&1; then
  echo "✅ ADMINDATA has data!" >&2
  echo "Fields available:" >&2
  echo "$ADMIN_RESULT" | jq -r '.features[0].attributes | keys | .[]' >&2
  echo >&2
  echo "Sample:" >&2
  echo "$ADMIN_RESULT" | jq '.features[0].attributes' >&2
  echo >&2
  
  # Try with Maine now
  echo "Trying Maine with OPSTFIPS instead of STFIP..." >&2
  ADMIN_ME=$(curl -s "${ADMIN_URL}?where=OPSTFIPS='23'&outFields=*&f=json&returnGeometry=false&resultRecordCount=1")
  ME_COUNT=$(echo "$ADMIN_ME" | jq -r '.features | length')
  echo "Maine schools found: $ME_COUNT" >&2
else
  echo "❌ ADMINDATA has no accessible data" >&2
fi

echo >&2
echo "📥 Alternative: Download CCD data files directly" >&2
echo "The NCES provides downloadable CSV/Excel files with all school characteristics:" >&2
echo "https://nces.ed.gov/ccd/files.asp" >&2
echo >&2
echo "These files include:" >&2
echo "  - Directory data (enrollment, grades, FTE)" >&2
echo "  - Membership data (demographics by race/ethnicity)" >&2
echo "  - Free/Reduced lunch data" >&2
echo >&2

# Check if we can use NCES API instead
echo "🔍 Checking NCES Data Lab API..." >&2
echo "NCES also has a Data Lab API that might work:" >&2
echo "https://nces.ed.gov/datalab/" >&2