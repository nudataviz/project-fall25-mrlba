#!/usr/bin/env bash

echo "🔍 Testing ADMINDATA with STABR='ME' for Maine..." >&2

ADMIN_URL="https://nces.ed.gov/opengis/rest/services/K12_School_Locations/EDGE_ADMINDATA_PUBLICSCH_2223/MapServer/0/query"
ADMIN_PARAMS="where=STABR='ME'&outFields=*&f=json&returnGeometry=false&resultRecordCount=1"

ADMIN_ME=$(curl -s "${ADMIN_URL}?${ADMIN_PARAMS}")
ME_COUNT=$(echo "$ADMIN_ME" | jq -r '.features | length')

echo "Maine schools found: $ME_COUNT" >&2

if [ "$ME_COUNT" -gt 0 ]; then
  echo "✅ Success! Here's a Maine school:" >&2
  echo "$ADMIN_ME" | jq '.features[0].attributes' >&2
fi