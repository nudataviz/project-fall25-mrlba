---
title: School Demographics Viewer
---

This page displays demographic and school information for Maine schools.
```js
import * as Inputs from "npm:@observablehq/inputs";

const demographics = await FileAttachment("demographics.csv").csv({typed: true});
const rows = demographics.filter(d => d.address && d.address.trim().length > 0);
const addresses = [...new Set(rows.map(d => d.address))].sort();
```
```js
// Show loading status
if (rows.length === 0) {
  display(html`<div class="demographics-card">
    <p>Loading school demographics data...</p>
  </div>`);
}
```
```js
const selectedAddress = view(Inputs.select(addresses, {label: "Select a school"}));
```
```js
const data = rows.find(d => d.address === selectedAddress);
```
```js
// Helper function to format status
function formatStatus(status) {
  const statuses = {
    "1": "Currently operational",
    "2": "Closed",
    "3": "Future",
    "4": "Inactive"
  };
  return statuses[status] || status;
}

// Helper function to format level
function formatLevel(level) {
  const levels = {
    "1": "Primary",
    "2": "Middle",
    "3": "High",
    "4": "Other"
  };
  return levels[level] || level;
}

// Helper function to format charter
function formatCharter(charter) {
  const values = {
    "1": "Yes",
    "2": "No"
  };
  return values[charter] || "N/A";
}
```
```js
html`<div class="demographics-card">
  <h2>${data?.address || "No school selected"}</h2>
  
  <div class="section">
    <h3>School Profile</h3>
    <table>
      <tr><th>School Type</th><td>${data?.school_type || "N/A"}</td></tr>
      <tr><th>NCES School ID</th><td>${data?.ncessch || "N/A"}</td></tr>
      <tr><th>Status</th><td>${data?.status ? formatStatus(data.status) : "N/A"}</td></tr>
      <tr><th>Students</th><td>${data?.enrollment?.toLocaleString() || "N/A"}</td></tr>
      <tr><th>Grades</th><td>${data?.grade_low || "?"} - ${data?.grade_high || "?"}</td></tr>
      <tr><th>Level</th><td>${data?.level ? formatLevel(data.level) : "N/A"}</td></tr>
      <tr><th>Charter School</th><td>${data?.charter ? formatCharter(data.charter) : "N/A"}</td></tr>
      <tr><th>Magnet School</th><td>${data?.magnet || "N/A"}</td></tr>
    </table>
  </div>

  <div class="section">
    <h3>School Details</h3>
    <table>
      <tr><th>County</th><td>${data?.county_name || "N/A"}</td></tr>
      <tr><th>Locale</th><td>${data?.locale || "N/A"}</td></tr>
      <tr><th>Classroom Teachers (FTE)</th><td>${data?.fte || "N/A"}</td></tr>
      ${data?.enrollment && data?.fte ? html`<tr><th>Student/Teacher Ratio</th><td>${(data.enrollment / data.fte).toFixed(2)}</td></tr>` : ''}
    </table>
  </div>

  ${data?.school_type === "Public" ? html`
  <div class="section">
    <h3>Enrollment by Race/Ethnicity</h3>
    <table>
      <tr><th>American Indian/Alaska Native</th><td>${data?.am?.toLocaleString() || "N/A"}</td></tr>
      <tr><th>Asian</th><td>${data?.asian?.toLocaleString() || "N/A"}</td></tr>
      <tr><th>Hispanic/Latino</th><td>${data?.hisp?.toLocaleString() || "N/A"}</td></tr>
      <tr><th>Black</th><td>${data?.black?.toLocaleString() || "N/A"}</td></tr>
      <tr><th>White</th><td>${data?.white?.toLocaleString() || "N/A"}</td></tr>
      <tr><th>Pacific Islander</th><td>${data?.pacific?.toLocaleString() || "N/A"}</td></tr>
      <tr><th>Two or More Races</th><td>${data?.tr?.toLocaleString() || "N/A"}</td></tr>
    </table>
  </div>

  <div class="section">
    <h3>Lunch Program</h3>
    <table>
      <tr><th>Total Enrollment</th><td>${data?.member?.toLocaleString() || "N/A"}</td></tr>
    </table>
  </div>
  ` : ''}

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
  max-width: 800px;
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
  width: 50%;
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