#!/usr/bin/env bash

echo "🔍 Checking Maine DOE pages for downloadable assessment data..." >&2
echo >&2

echo "1️⃣ Checking Data Warehouse page..." >&2
WAREHOUSE_PAGE=$(curl -s -L "https://www.maine.gov/doe/data-reporting/warehouse")

# Look for download links (CSV, Excel, xlsx, xls)
if echo "$WAREHOUSE_PAGE" | grep -qi "\.csv\|\.xlsx\|\.xls\|download"; then
  echo "   ✅ Found download links on warehouse page!" >&2
  echo "   File links found:" >&2
  echo "$WAREHOUSE_PAGE" | grep -oiE 'href="[^"]*\.(csv|xlsx|xls)"' | head -10 >&2
fi

echo >&2
echo "2️⃣ Checking Testing & Accountability page..." >&2
ASSESS_PAGE=$(curl -s -L "https://www.maine.gov/doe/Testing_Accountability")

if echo "$ASSESS_PAGE" | grep -qi "results\|data\|download\|report"; then
  echo "   ✅ Found assessment-related content!" >&2
  echo "   Links found:" >&2
  echo "$ASSESS_PAGE" | grep -oiE 'href="[^"]*"[^>]*>.*?(result|data|download|report|proficiency).*?</a>' | head -10 >&2
fi

# Look specifically for file downloads
if echo "$ASSESS_PAGE" | grep -qi "\.csv\|\.xlsx\|\.xls"; then
  echo "   ✅ Found downloadable files!" >&2
  echo "$ASSESS_PAGE" | grep -oiE 'href="[^"]*\.(csv|xlsx|xls)"' | head -10 >&2
fi

echo >&2
echo "3️⃣ Checking for school-level results files..." >&2

# Common patterns for assessment file URLs
TEST_URLS=(
  "https://www.maine.gov/doe/sites/maine.gov.doe/files/inline-files/School_Assessment_Results_2023.xlsx"
  "https://www.maine.gov/doe/sites/maine.gov.doe/files/inline-files/assessment_results_2023.csv"
  "https://www.maine.gov/doe/data-reporting/warehouse/assessment-data"
)

for url in "${TEST_URLS[@]}"; do
  STATUS=$(curl -s -o /dev/null -w "%{http_code}" -L "$url")
  echo "   Testing: $(basename $url) - Status $STATUS" >&2
done

echo >&2
echo "4️⃣ Looking for school report card data..." >&2
REPORTCARD_PAGE=$(curl -s -L "https://www.maine.gov/doe/schools/reportcards" 2>/dev/null)

if [ -n "$REPORTCARD_PAGE" ]; then
  if echo "$REPORTCARD_PAGE" | grep -qi "download\|data\|\.csv\|\.xlsx"; then
    echo "   ✅ Found report card page with data!" >&2
    echo "$REPORTCARD_PAGE" | grep -oiE 'href="[^"]*\.(csv|xlsx|xls)"' | head -5 >&2
  fi
fi

echo >&2
echo "📋 Summary:" >&2
echo "   Please manually check these pages in your browser:" >&2
echo "   - https://www.maine.gov/doe/data-reporting/warehouse" >&2
echo "   - https://www.maine.gov/doe/Testing_Accountability" >&2
echo >&2
echo "   Look for any links to:" >&2
echo "   - 'Assessment Results by School'" >&2
echo "   - 'School Performance Data'" >&2
echo "   - 'Download Data' or 'Export Data'" >&2
echo "   - Files ending in .csv or .xlsx" >&2