---
title: ACS Demographics Viewer
---

This page displays demographic data from `demographics.csv`.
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
const selectedAddress = view(Inputs.select(addresses, {label: "Select an address"}));
```
```js
const data = rows.find(d => d.address === selectedAddress);
```
```js
html`<div class="demographics-card">
  <h2>${data?.address || "No address selected"}</h2>
  <p><strong>FIPS GEOID:</strong> ${data?.geoid || "N/A"}</p>
  <p><strong>Location:</strong> ${data?.state}-${data?.county}-${data?.tract}${data?.block ? `-${data?.block}` : ""}</p>
  <hr>
  <table>
    <tr><th>Median household income</th><td>$${data?.income?.toLocaleString() || "N/A"}</td></tr>
    <tr><th>Poverty rate</th><td>${data?.poverty_rate?.toFixed(1) || "N/A"}%</td></tr>
    <tr><th>Poverty (count)</th><td>${data?.poverty_below || "N/A"} of ${data?.poverty_total || "N/A"}</td></tr>
    <tr><th>Unemployment rate</th><td>${data?.unemployment?.toFixed(1) || "N/A"}%</td></tr>
    <tr><th>White population</th><td>${data?.white?.toLocaleString() || "N/A"}</td></tr>
    <tr><th>Black population</th><td>${data?.black?.toLocaleString() || "N/A"}</td></tr>
    <tr><th>Hispanic/Latino population</th><td>${data?.hispanic?.toLocaleString() || "N/A"}</td></tr>
    <tr><th>Bachelor's degree or higher</th><td>${data?.bachelors?.toFixed(1) || "N/A"}%</td></tr>
    <tr><th>Median age</th><td>${data?.median_age?.toFixed(1) || "N/A"}</td></tr>
  </table>
</div>`
```

<style>
.demographics-card {
  max-width: 700px;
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
}

.demographics-card table {
  width: 100%;
  margin-top: 1rem;
}

.demographics-card th {
  text-align: left;
  padding: 0.5rem;
  color: #444;
  font-weight: 600;
}

.demographics-card td {
  text-align: right;
  padding: 0.5rem;
  font-weight: 600;
}

.demographics-card tr:nth-child(odd) {
  background: #f3f3f3;
}
</style>