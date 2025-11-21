#!/usr/bin/env bash

echo "🔍 Exploring Urban Institute Education Data API for Maine..." >&2
echo >&2

# Check what endpoints are available
echo "1️⃣ Testing graduation rates endpoint..." >&2
GRAD_URL="https://educationdata.urban.org/api/v1/schools/ccd/graduation-rates/2022/?state_location=ME&grade=9"

GRAD_DATA=$(curl -s "$GRAD_URL")
if echo "$GRAD_DATA" | jq empty 2>/dev/null; then
  GRAD_COUNT=$(echo "$GRAD_DATA" | jq '.results | length')
  echo "   ✅ Found $GRAD_COUNT graduation rate records" >&2
  echo "   Sample graduation data fields:" >&2
  echo "$GRAD_DATA" | jq -r '.results[0] | keys[]' 2>/dev/null | head -20 >&2
  echo >&2
  echo "   Sample school:" >&2
  echo "$GRAD_DATA" | jq '.results[0]' 2>/dev/null >&2
fi

echo >&2
echo "2️⃣ Testing assessment/achievement endpoint..." >&2
ASSESS_URL="https://educationdata.urban.org/api/v1/schools/edfacts/assessments/2022/?state_location=ME"

ASSESS_DATA=$(curl -s "$ASSESS_URL")
if echo "$ASSESS_DATA" | jq empty 2>/dev/null; then
  ASSESS_COUNT=$(echo "$ASSESS_DATA" | jq '.results | length')
  echo "   ✅ Found $ASSESS_COUNT assessment records" >&2
  echo "   Sample assessment fields:" >&2
  echo "$ASSESS_DATA" | jq -r '.results[0] | keys[]' 2>/dev/null | head -20 >&2
  echo >&2
  echo "   Sample school assessment:" >&2
  echo "$ASSESS_DATA" | jq '.results[0]' 2>/dev/null >&2
fi

echo >&2
echo "3️⃣ Checking chronic absenteeism..." >&2
CHRONIC_URL="https://educationdata.urban.org/api/v1/schools/crdc/chronic-absenteeism/2020/?state_location=ME"

CHRONIC_DATA=$(curl -s "$CHRONIC_URL")
if echo "$CHRONIC_DATA" | jq empty 2>/dev/null; then
  CHRONIC_COUNT=$(echo "$CHRONIC_DATA" | jq '.results | length')
  echo "   ✅ Found $CHRONIC_COUNT chronic absenteeism records" >&2
  echo "   Sample fields:" >&2
  echo "$CHRONIC_DATA" | jq -r '.results[0] | keys[]' 2>/dev/null | head -15 >&2
fi

echo >&2
echo "📊 Summary:" >&2
echo "   We can fetch:" >&2
echo "   - Graduation rates (4-year cohort)" >&2
echo "   - Assessment proficiency (Math, Reading)" >&2
echo "   - Chronic absenteeism rates" >&2
echo >&2
echo "   All data can be joined by NCESSCH ID!" >&2