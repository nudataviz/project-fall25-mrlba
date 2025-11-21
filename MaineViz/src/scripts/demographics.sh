#!/usr/bin/env bash

ADDR="515+1st+St+NW&city=Washington&state=DC&zip=20001"

echo "🔎 Geocoding address..."
GEO=$(curl -s "https://geocoding.geo.census.gov/geocoder/geographies/address?street=$ADDR&benchmark=Public_AR_Current&vintage=Current_Current&format=json")

STATE=$(echo $GEO | jq -r '.result.addressMatches[0].geographies["Census Tracts"][0].STATE')
COUNTY=$(echo $GEO | jq -r '.result.addressMatches[0].geographies["Census Tracts"][0].COUNTY')
TRACT=$(echo $GEO | jq -r '.result.addressMatches[0].geographies["Census Tracts"][0].TRACT')
MATCHED=$(echo $GEO | jq -r '.result.addressMatches[0].matchedAddress')

echo "➡️  Address matched: $MATCHED"
echo "➡️  State: $STATE   County: $COUNTY   Tract: $TRACT"
echo

echo "📡 Fetching ACS data..."

ACS=$(curl -s "https://api.census.gov/data/2023/acs/acs5/profile?get=NAME,DP03_0119PE,DP03_0128PE,DP05_0037E,DP05_0038E,DP05_0071E,DP02_0067PE,DP05_0017E&for=tract:$TRACT&in=state:$STATE%20county:$COUNTY")

echo "RAW ACS RESPONSE:"
echo $ACS
echo

NAME=$(echo $ACS | jq -r '.[1][0]')
POVERTY_RATE=$(echo $ACS | jq -r '.[1][1]')
UNEMPLOYMENT=$(echo $ACS | jq -r '.[1][2]')
RACE_WHITE=$(echo $ACS | jq -r '.[1][3]')
RACE_BLACK=$(echo $ACS | jq -r '.[1][4]')
HISPANIC=$(echo $ACS | jq -r '.[1][5]')
EDUC_BACHELORS=$(echo $ACS | jq -r '.[1][6]')
MEDIAN_AGE=$(echo $ACS | jq -r '.[1][7]')

echo "🏁 Results for: $NAME"
echo ""
printf "%-35s %s%%\n" "Poverty Rate:" "$POVERTY_RATE"
printf "%-35s %s%%\n" "Unemployment Rate:" "$UNEMPLOYMENT"
echo ""
printf "%-35s %s\n"  "Race - White:" "$RACE_WHITE"
printf "%-35s %s\n"  "Race - Black:" "$RACE_BLACK"
printf "%-35s %s\n"  "Race - Hispanic/Latino:" "$HISPANIC"
echo ""
printf "%-35s %s%%\n" "Education - Bachelor's or higher:" "$EDUC_BACHELORS"
printf "%-35s %s\n"  "Median Age:" "$MEDIAN_AGE"
