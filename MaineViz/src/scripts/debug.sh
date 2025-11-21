#!/usr/bin/env bash
# Debug version to see available fields

set -o pipefail

echo "📡 Fetching one Maine public school to see available fields..." >&2

PUBLIC_URL="https://nces.ed.gov/opengis/rest/services/K12_School_Locations/EDGE_GEOCODE_PUBLICSCH_2324/MapServer/0/query"
PUBLIC_PARAMS="where=STFIP='23'&outFields=*&f=json&returnGeometry=false&resultRecordCount=1"

PUBLIC_JSON=$(curl -s "${PUBLIC_URL}?${PUBLIC_PARAMS}")

echo "🧾 Available fields in public schools:" >&2
echo "$PUBLIC_JSON" | jq '.features[0].attributes | keys' >&2
echo >&2

echo "🧾 Sample public school data:" >&2
echo "$PUBLIC_JSON" | jq '.features[0].attributes' >&2
echo >&2

echo "📡 Fetching one Maine private school to see available fields..." >&2

PRIVATE_URL="https://nces.ed.gov/opengis/rest/services/K12_School_Locations/EDGE_GEOCODE_PRIVATESCH_2324/MapServer/0/query"
PRIVATE_PARAMS="where=STFIP='23'&outFields=*&f=json&returnGeometry=false&resultRecordCount=1"

PRIVATE_JSON=$(curl -s "${PRIVATE_URL}?${PRIVATE_PARAMS}")

echo "🧾 Available fields in private schools:" >&2
echo "$PRIVATE_JSON" | jq '.features[0].attributes | keys' >&2
echo >&2

echo "🧾 Sample private school data:" >&2
echo "$PRIVATE_JSON" | jq '.features[0].attributes' >&2