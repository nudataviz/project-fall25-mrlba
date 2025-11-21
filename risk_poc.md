---
title: School Closure Risk Assessment POC with Demographics, Enrollment, and EPA data
---

# Risk Assessment POC 
This page is a POC that displays demographic and school information for Maine schools. The intent is to merge this with the Interactive Map view so that when a school is selected, these data are presented (albeit in a much more compact and consumable fashion).
```js
import * as Inputs from "npm:@observablehq/inputs";
import * as Plot from "npm:@observablehq/plot";

const demographics = await FileAttachment("data/demographics.csv").csv({typed: true});
const childPop = await FileAttachment("data/tract_child_population.csv").csv({typed: true});
const enrollmentHistory = await FileAttachment("data/school_enrollment_timeseries.csv").csv({typed: true});
const epaSites = await FileAttachment("data/epa_sites.csv").csv({typed: true});

// Haversine distance function (returns distance in miles)
function distance(lat1, lon1, lat2, lon2) {
  const R = 3959; // Earth's radius in miles
  const dLat = (lat2 - lat1) * Math.PI / 180;
  const dLon = (lon2 - lon1) * Math.PI / 180;
  const a = Math.sin(dLat/2) * Math.sin(dLat/2) +
            Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) *
            Math.sin(dLon/2) * Math.sin(dLon/2);
  const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
  return R * c;
}

const rows = demographics.filter(d => d.address && d.address.trim().length > 0);

const addresses = rows.map(school => {
  const lat = Number(school.lat);
  const lon = Number(school.lon);
  
  const nearby = lat && lon && !isNaN(lat) && !isNaN(lon) ? 
    epaSites.some(site => {
      const siteLat = Number(site.lat);
      const siteLon = Number(site.lon);
      return distance(lat, lon, siteLat, siteLon) < 2;
    }) :
    false;
  
  return school.address + (nearby ? " ⚠️" : "");
}).sort();

function formatStatus(status) {
  const statuses = {"1": "Currently operational", "2": "Closed", "3": "Future", "4": "Inactive"};
  return statuses[status] || status || "N/A";
}

if (rows.length === 0) {
  display(html`<div class="demographics-card">
    <p>Loading school demographics data...</p>
  </div>`);
}
```
```js
const selectedAddress = view(Inputs.select(addresses, {
  label: "Select a school"
}));
```
```js
// Clean the address (remove the warning icon if present)
const cleanAddress = selectedAddress.replace(" ⚠️", "");
const data = rows.find(d => d.address === cleanAddress);
```
```js
// Get child population time series for this school's tract
const tractData = data?.geoid ? childPop.filter(d => d.geoid === data.geoid) : [];

// Calculate 10-year trend
const trend = tractData.length > 0 ? 
  ((tractData[tractData.length - 1].pop_under_5 - tractData[0].pop_under_5) / tractData[0].pop_under_5 * 100) : 
  null;

  // After getting tractData, also get enrollment history
const enrollmentData = data?.ncessch ? 
  enrollmentHistory.filter(d => d.ncessch === data.ncessch).sort((a, b) => a.year - b.year) : 
  [];

// Calculate enrollment trend
const enrollTrend = enrollmentData.length > 1 ? 
  ((enrollmentData[enrollmentData.length - 1].enrollment - enrollmentData[0].enrollment) / enrollmentData[0].enrollment * 100) : 
  null;

// Find nearby EPA sites (within 2 miles)
const nearbySites = data?.lat && data?.lon ? 
  epaSites
    .map(site => ({
      ...site,
      distance: distance(data.lat, data.lon, site.lat, site.lon)
    }))
    .filter(site => site.distance < 2)
    .sort((a, b) => a.distance - b.distance) :
  [];
```
```js
html`<div class="demographics-card">
  <h2>${data?.address || "No school selected"}</h2>
  
  <div class="section">
    <h3>School Profile</h3>
    <table>
      <tr><th>School Type</th><td>${data?.school_type || "N/A"}</td></tr>
      <tr><th>NCES School ID</th><td>${data?.ncessch || "N/A"}</td></tr>
      <tr><th>Status</th><td>${formatStatus(data?.status)}</td></tr>
      <tr><th>Type</th><td>${data?.school_type_text || "N/A"}</td></tr>
      <tr><th>Level</th><td>${data?.level || "N/A"}</td></tr>
      <tr><th>Students</th><td>${data?.enrollment?.toLocaleString() || "N/A"}</td></tr>
      <tr><th>Grades</th><td>${data?.grade_low || "?"} - ${data?.grade_high || "?"}</td></tr>
      <tr><th>Virtual</th><td>${data?.virtual || "N/A"}</td></tr>
      <tr><th>Charter School</th><td>${data?.charter || "N/A"}</td></tr>
      <tr><th>Magnet School</th><td>${data?.magnet || "N/A"}</td></tr>
    </table>
  </div>

  <div class="section">
    <h3>School Details</h3>
    <table>
      <tr><th>County</th><td>${data?.county_name || "N/A"}</td></tr>
      <tr><th>Locale</th><td>${data?.locale || "N/A"}</td></tr>
      <tr><th>Classroom Teachers (FTE)</th><td>${data?.fte || "N/A"}</td></tr>
      <tr><th>Student/Teacher Ratio</th><td>${data?.student_teacher_ratio ? Number(data.student_teacher_ratio).toFixed(2) : "N/A"}</td></tr>
    </table>
  </div>

  ${data?.school_type === "Public" && (data?.pk || data?.kg || data?.g01 || data?.g02 || data?.g03 || data?.g04 || data?.g05 || data?.g06 || data?.g07 || data?.g08 || data?.g09 || data?.g10 || data?.g11 || data?.g12) ? html`
  <div class="section">
    <h3>Enrollment by Grade</h3>
    <table>
      ${data?.pk && data.pk !== "null" ? html`<tr><th>Pre-K</th><td>${data.pk}</td></tr>` : ''}
      ${data?.kg && data.kg !== "null" ? html`<tr><th>Kindergarten</th><td>${data.kg}</td></tr>` : ''}
      ${data?.g01 && data.g01 !== "null" ? html`<tr><th>Grade 1</th><td>${data.g01}</td></tr>` : ''}
      ${data?.g02 && data.g02 !== "null" ? html`<tr><th>Grade 2</th><td>${data.g02}</td></tr>` : ''}
      ${data?.g03 && data.g03 !== "null" ? html`<tr><th>Grade 3</th><td>${data.g03}</td></tr>` : ''}
      ${data?.g04 && data.g04 !== "null" ? html`<tr><th>Grade 4</th><td>${data.g04}</td></tr>` : ''}
      ${data?.g05 && data.g05 !== "null" ? html`<tr><th>Grade 5</th><td>${data.g05}</td></tr>` : ''}
      ${data?.g06 && data.g06 !== "null" ? html`<tr><th>Grade 6</th><td>${data.g06}</td></tr>` : ''}
      ${data?.g07 && data.g07 !== "null" ? html`<tr><th>Grade 7</th><td>${data.g07}</td></tr>` : ''}
      ${data?.g08 && data.g08 !== "null" ? html`<tr><th>Grade 8</th><td>${data.g08}</td></tr>` : ''}
      ${data?.g09 && data.g09 !== "null" ? html`<tr><th>Grade 9</th><td>${data.g09}</td></tr>` : ''}
      ${data?.g10 && data.g10 !== "null" ? html`<tr><th>Grade 10</th><td>${data.g10}</td></tr>` : ''}
      ${data?.g11 && data.g11 !== "null" ? html`<tr><th>Grade 11</th><td>${data.g11}</td></tr>` : ''}
      ${data?.g12 && data.g12 !== "null" ? html`<tr><th>Grade 12</th><td>${data.g12}</td></tr>` : ''}
    </table>
  </div>
  ` : ''}

  ${data?.school_type === "Public" && (data?.am || data?.asian || data?.hispanic || data?.black || data?.white || data?.pacific || data?.two_or_more) ? html`
  <div class="section">
    <h3>Enrollment by Race/Ethnicity</h3>
    <table>
      ${data?.am && data.am !== "null" ? html`<tr><th>American Indian/Alaska Native</th><td>${Number(data.am).toLocaleString()}</td></tr>` : ''}
      ${data?.asian && data.asian !== "null" ? html`<tr><th>Asian</th><td>${Number(data.asian).toLocaleString()}</td></tr>` : ''}
      ${data?.hispanic && data.hispanic !== "null" ? html`<tr><th>Hispanic/Latino</th><td>${Number(data.hispanic).toLocaleString()}</td></tr>` : ''}
      ${data?.black && data.black !== "null" ? html`<tr><th>Black</th><td>${Number(data.black).toLocaleString()}</td></tr>` : ''}
      ${data?.white && data.white !== "null" ? html`<tr><th>White</th><td>${Number(data.white).toLocaleString()}</td></tr>` : ''}
      ${data?.pacific && data.pacific !== "null" ? html`<tr><th>Pacific Islander</th><td>${Number(data.pacific).toLocaleString()}</td></tr>` : ''}
      ${data?.two_or_more && data.two_or_more !== "null" ? html`<tr><th>Two or More Races</th><td>${Number(data.two_or_more).toLocaleString()}</td></tr>` : ''}
    </table>
  </div>
  ` : ''}

  ${data?.school_type === "Public" ? html`
  <div class="section">
    <h3>Lunch Program</h3>
    <table>
      <tr><th>Free lunch eligible</th><td>${data?.free_lunch?.toLocaleString() || "N/A"}</td></tr>
      <tr><th>Reduced-price eligible</th><td>${data?.reduced_lunch?.toLocaleString() || "N/A"}</td></tr>
      <tr><th>Direct certification</th><td>${data?.direct_cert?.toLocaleString() || "N/A"}</td></tr>
      <tr><th>Total Free/Reduced lunch</th><td>${data?.total_frl?.toLocaleString() || "N/A"}</td></tr>
    </table>
  </div>
  ` : ''}

  ${tractData.length > 0 ? html`
  <div class="section">
    <h3>Enrollment Pressure Indicator: Children Under 5 (Census Tract)</h3>
    <p class="subtitle">
      <strong>10-year trend:</strong> ${trend !== null ? (trend > 0 ? `+${trend.toFixed(1)}%` : `${trend.toFixed(1)}%`) : "N/A"}
      ${trend !== null && trend < -10 ? html`<span style="color: #d9534f; font-weight: bold;"> ⚠️ Significant decline</span>` : ''}
      ${trend !== null && trend > 10 ? html`<span style="color: #5cb85c; font-weight: bold;"> ↑ Growth</span>` : ''}
    </p>
    <div style="margin-top: 1rem;">
      ${Plot.plot({
        width: 700,
        height: 300,
        marginLeft: 60,
        x: {label: "Year"},
        y: {label: "Population Under 5", grid: true},
        marks: [
          Plot.lineY(tractData, {x: "year", y: "pop_under_5", stroke: "#007bff", strokeWidth: 2}),
          Plot.dot(tractData, {x: "year", y: "pop_under_5", fill: "#007bff", r: 4}),
          Plot.ruleY([0])
        ]
      })}
    </div>
  </div>
  ` : ''}

  ${enrollmentData.length > 0 && tractData.length > 0 ? html`
  <div class="section">
    <h3>Enrollment vs. Demographic Trends</h3>
    <p class="subtitle">
      <strong>Enrollment trend (${enrollmentData[0]?.year}-${enrollmentData[enrollmentData.length-1]?.year}):</strong> 
      ${enrollTrend !== null ? (enrollTrend > 0 ? `+${enrollTrend.toFixed(1)}%` : `${enrollTrend.toFixed(1)}%`) : "N/A"}
      ${trend !== null && enrollTrend !== null && Math.abs(enrollTrend - trend) > 15 ? html`<span style="color: #f0ad4e; font-weight: bold;"> ⚠️ Diverging from demographics</span>` : ''}
    </p>
    <div style="margin-top: 1rem;">
      ${Plot.plot({
        width: 700,
        height: 350,
        marginLeft: 60,
        x: {label: "Year"},
        y: {label: "Normalized Index (2014 = 100)", grid: true},
        color: {legend: true},
        marks: [
          // Normalize both series to index (first year = 100)
          Plot.lineY(
            enrollmentData.map(d => ({
              year: d.year,
              value: (d.enrollment / enrollmentData[0].enrollment) * 100,
              series: "School Enrollment"
            })),
            {x: "year", y: "value", stroke: "series", strokeWidth: 2.5}
          ),
          Plot.lineY(
            tractData.map(d => ({
              year: d.year,
              value: (d.pop_under_5 / tractData[0].pop_under_5) * 100,
              series: "Children Under 5 (Tract)"
            })),
            {x: "year", y: "value", stroke: "series", strokeWidth: 2.5}
          ),
          Plot.ruleY([100], {stroke: "#999", strokeDasharray: "4 2"})
        ]
      })}
    </div>
  </div>
` : ''}

${html`
  <div class="section">
    <h3>Environmental Site Status</h3>
    ${nearbySites.length > 0 ? html`
      <p class="subtitle" style="color: #d9534f; font-weight: bold;">
        ⚠️ ${nearbySites.length} EPA contaminated site(s) within 2 miles
      </p>
      <table>
        ${nearbySites.slice(0, 5).map(site => html`
          <tr>
            <th>${site.site_name}</th>
            <td>
              ${site.type}<br>
              <span style="font-size: 0.85em; color: ${site.status === 'Resolved' ? '#5cb85c' : '#d9534f'};">
                ${site.status}
              </span><br>
              <span style="font-size: 0.85em;">${site.distance.toFixed(2)} mi</span>
            </td>
          </tr>
        `)}
      </table>
    ` : html`
      <p style="color: #5cb85c;">✓ No known EPA contaminated sites within 2 miles</p>
    `}
  </div>
`}

  <div class="section">
    <h3>Census Tract Demographics</h3>
    <p class="subtitle">
      <strong>FIPS GEOID:</strong> ${data?.geoid || "N/A"}<br>
      <strong>Location:</strong> ${data?.state}-${data?.county}-${data?.tract}${data?.block ? `-${data?.block}` : ""}
    </p>
    <table>
      <tr><th>Median household income</th><td>$${data?.income?.toLocaleString() || "N/A"}</td></tr>
      <tr><th>Poverty rate</th><td>${data?.poverty_rate?.toFixed(1) || "N/A"}%</td></tr>
      <tr><th>Poverty (count)</th><td>${data?.poverty_below || "N/A"} of ${data?.poverty_total || "N/A"}</td></tr>
      <tr><th>Unemployment rate</th><td>${data?.unemployment?.toFixed(1) || "N/A"}%</td></tr>
      <tr><th>White population</th><td>${data?.white_census?.toLocaleString() || "N/A"}</td></tr>
      <tr><th>Black population</th><td>${data?.black_census?.toLocaleString() || "N/A"}</td></tr>
      <tr><th>Hispanic/Latino population</th><td>${data?.hispanic_census?.toLocaleString() || "N/A"}</td></tr>
      <tr><th>Bachelor's degree or higher</th><td>${data?.bachelors?.toFixed(1) || "N/A"}%</td></tr>
      <tr><th>Median age</th><td>${data?.median_age?.toFixed(1) || "N/A"}</td></tr>
    </table>
  </div>
</div>`
```

<style>
.demographics-card {
  max-width: 900px;
  margin: 2rem auto;
  padding: 2rem;
  background: white;
  border: 1px solid #ddd;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.demographics-card h2 {
  margin-top: 0;
  color: #333;
  border-bottom: 2px solid #007bff;
  padding-bottom: 0.5rem;
}

.demographics-card .section {
  margin-top: 2rem;
}

.demographics-card h3 {
  font-size: 1.1rem;
  color: #555;
  margin-bottom: 0.75rem;
  border-bottom: 1px solid #eee;
  padding-bottom: 0.25rem;
}

.demographics-card .subtitle {
  margin: 0.5rem 0 1rem 0;
  color: #666;
  font-size: 0.9rem;
}

.demographics-card table {
  width: 100%;
  margin-top: 0.5rem;
}

.demographics-card th {
  text-align: left;
  padding: 0.5rem;
  color: #444;
  font-weight: 600;
  width: 60%;
}

.demographics-card td {
  text-align: right;
  padding: 0.5rem;
  font-weight: 600;
}

.demographics-card tr:nth-child(odd) {
  background: #f8f9fa;
}
</style>


```js
// Can we add trend lines to the time series graphs? Linear regression? Whatever it's called. Projections of future enrollment and children under 5 populations would be very interesting to suggest a year where the school is in danger. We need total capacity of the school, and some kind of threshold beyond which the school cannot sustain itself with the existing enrollment. 

// Another very intersting time series animation would be closures over the past ten years. We need to show which schools have closed, and if we can animate that, it might illustrate where the closures are clustering as well. 

// From page 8 - https://www.maine.gov/doe/sites/maine.gov.doe/files/inline-files/Governors%20Commission%20-%20School%20Facility%20Inventory%20Summary%20Report%20-%201.30.2025.pdf
// (for risk assessment by county)
// Table 7. Underenrolled Schools by County (excluding CTEs)
// Total #
// Schools
// CTE
// Schools
// Schools
// >300 Sq Ft
// per Student
// (Non-CTE)
// % of Schools
// >300 Sq Ft
// per Student
// Knox 21 1 8 40%
// Aroostook 42 5 17 38%
// Washington 35 2 11 33%
// Hancock 35 1 11 32%
// Waldo 26 1 6 24%
// Somerset 31 1 7 23%
// Franklin 17 1 3 19%
// Lincoln 18 0 3 17%
// Oxford 31 2 5 14%
// Piscataquis 8 0 1 13%
// Kennebec 52 2 6 12%
// York 61 2 7 12%
// Sagadahoc 18 1 2 12%
// Penobscot 69 3 7 11%
// Cumberland 94 4 9 9%
// Androscoggin 36 1 1 3%
// Total 594 27 104 17%
```