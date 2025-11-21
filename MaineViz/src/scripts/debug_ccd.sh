#!/usr/bin/env bash
# Debug script to explore available NCES layers

echo "🔍 Checking available layers in the K12_School_Locations service..." >&2

# Get list of all layers
BASE_URL="https://nces.ed.gov/opengis/rest/services/K12_School_Locations"

echo "📡 Fetching service information..." >&2

curl -s "${BASE_URL}?f=json" | jq -r '.services[] | "\(.name) - \(.type)"' >&2

echo >&2
echo "🔍 Let's check some specific layers for public schools:" >&2
echo >&2

# Try different layer indices
for LAYER in 0 1 2 3; do
  echo "--- Testing layer $LAYER ---" >&2
  
  TEST_URL="${BASE_URL}/EDGE_GEOCODE_PUBLICSCH_2324/MapServer/${LAYER}/query"
  TEST_PARAMS="where=STFIP='23'&outFields=*&f=json&returnGeometry=false&resultRecordCount=1"
  
  RESULT=$(curl -s "${TEST_URL}?${TEST_PARAMS}")
  
  # Check if we got data
  COUNT=$(echo "$RESULT" | jq -r '.features | length' 2>/dev/null || echo "0")
  
  if [ "$COUNT" != "0" ] && [ "$COUNT" != "null" ]; then
    echo "✅ Layer $LAYER has data! ($COUNT schools)" >&2
    echo "📝 Available fields:" >&2
    echo "$RESULT" | jq -r '.features[0].attributes | keys | .[]' >&2
    echo >&2
    echo "📄 Sample school:" >&2
    echo "$RESULT" | jq '.features[0].attributes' >&2
    echo >&2
  else
    ERROR=$(echo "$RESULT" | jq -r '.error.message' 2>/dev/null)
    if [ -n "$ERROR" ] && [ "$ERROR" != "null" ]; then
      echo "❌ Layer $LAYER error: $ERROR" >&2
    else
      echo "⚠️  Layer $LAYER: No data or invalid" >&2
    fi
  fi
  echo >&2
done

# Also check if there's a separate CCD service
echo "🔍 Checking for other NCES services..." >&2

for SERVICE in "CCD" "Public_School_Characteristics" "School_Districts"; do
  SERVICE_URL="https://nces.ed.gov/opengis/rest/services/${SERVICE}"
  
  RESULT=$(curl -s "${SERVICE_URL}?f=json" 2>/dev/null)
  
  if echo "$RESULT" | jq empty 2>/dev/null; then
    echo "✅ Found service: $SERVICE" >&2
    echo "$RESULT" | jq -r '.layers[]? | "  Layer \(.id): \(.name)"' >&2
  fi
done