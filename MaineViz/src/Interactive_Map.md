---
title: Interactive Map
---
Visual of all schools Pre-K to High School on a map of Maine for the school year of 2023-2024.
---
## Background Information Needed To Understand Visuals:
Accounding to Maine's DOE
- Types of Schools:
**Public** - Schools funded by taxpayers and operated by local school districts, open to all students in their area with no tuition.
**Private Special Purpose** - Private schools serving specific student populations or specialized needs, such as schools for students with disabilities.
**Private Non-Sectarian** - Private schools without religious affiliation that charge tuition and offer general education.
**Private Sectarian** - Private schools affiliated with religious organizations that incorporate faith-based teachings into their curriculum.
**Private** - 60% Publicly Funded - Private schools that receive most of their funding from public sources while maintaining private governance.
**Charter** - Publicly funded schools operating independently under a charter with more curriculum flexibility but no tuition.
**Technology Center** - Vocational centers providing specialized training in trades and technical skills to high school students.
**Technology Region** - Regional centers providing technology infrastructure and support services to multiple school districts.
**Regional Program Location** - Sites hosting specialized programs like special education services that serve students from multiple districts.
**Indian Education** - Schools operated by or serving Native American tribal communities.
**Unorganized Territory** - Schools in areas without formal municipal government, typically remote or rural locations.
**Nontraditional Limited Purpose** - Alternative education programs like online schools or learning centers offering limited services outside traditional models.
**Magnet** - Public schools with specialized themes or curricula designed to attract students from across district boundaries.
**State Operated** - Schools run directly by the state rather than local districts, often serving specialized populations.

# Types of Schools in Maine 2024-2025
```js
public_schools_lastyear = 546
private_special_purpose_schools_lastyear = 89
private_non_sectarian_schools_lastyear = 34
private_sectarian_schools_lastyear = 16
private_schools_lastyear = 13
charter_schools_lastyear = 11
tech_centers_lastyear = 19
tech_regional_centers_lastyear = 8
regional_program_location_sites_lastyear = 5
Indian_edcuation_lastyear = 3
unorganized_territory_lastyear = 3
nontraditional_limited_purpose_schools_lastyear = 2
magnet_schools_lastyear = 1
state_operated_schools_lastyear = 1
total_schools_lastyear = 751
```

---
## Data Notes:
- **School points** are colored by type (elementary = green, middle = blue, high = purple, other = gray)
- **Private schools** have a black outline to distinguish them from public schools
- **Hover** over any dot to see school details including name, location, type, and enrollment
- Use the **filters** above to show/hide different school types and ownership categories
- **County boundaries** shown in light gray for geographic context

```js
import * as Plot from "npm:@observablehq/plot";
import {feature} from "npm:topojson-client";
```

```js
// Load county boundaries directly from CDN
const us = await fetch("https://cdn.jsdelivr.net/npm/us-atlas@3/counties-10m.json").then(r => r.json());
const counties = feature(us, us.objects.counties)
  .features
  .filter(d => d.id.startsWith("23"));
```

```js
// Fetch Maine schools data directly from NCES API
const url = "https://nces.ed.gov/opengis/rest/services/K12_School_Locations/EDGE_GEOCODE_PUBLICSCH_2324/MapServer/0/query";

const params = new URLSearchParams({
  where: "STFIP='23'",  // Maine FIPS code
  outFields: "NCESSCH,NAME,STREET,CITY,STATE,ZIP,LAT,LON,NMCNTY,LOCALE",
  f: "json",
  returnGeometry: "false"
});
```
```js
// Determine school type from grades
function determineTypeFromGrades(gradeLow, gradeHigh) {
  const gradeMap = {
    "PK": -1, "KG": 0, "0": 0,
    "1": 1, "2": 2, "3": 3, "4": 4, "5": 5,
    "6": 6, "7": 7, "8": 8, 
    "9": 9, "10": 10, "11": 11, "12": 12,
    "Adult": 13
  };
  
  const low = gradeMap[gradeLow] ?? 0;
  const high = gradeMap[gradeHigh] ?? 12;
  const span = high - low;
  
  // K-12 and similar wide-range schools (spans 8+ grades)
  if (span >= 8) return "k-12";
  
  // Elementary only: PK-5 or PK-6
  if (high <= 6 && low <= 0) return "elementary";
  
  // Middle only: 6-8 or 7-8
  if (low >= 5 && high <= 8) return "middle";
  
  // High only: 9-12
  if (low >= 9 && high <= 12) return "high";
  
  // Elementary-Middle combo: e.g., K-8, PK-8
  if (low <= 0 && high === 8) return "elementary-middle";
  
  // Middle-High combo: e.g., 6-12, 7-12
  if (low >= 5 && low <= 7 && high === 12) return "middle-high";
  
  // Special cases
  if (high === 0 || gradeHigh === "Adult") return "special";
  
  return "other";
}

// Fallback: Check for school type from name
function determineSchoolType(name) {
  if (!name) return "other";
  const n = name.toLowerCase();
  if (n.includes("elementary") || n.includes("elem") || n.includes("primary")) return "elementary";
  if (n.includes("middle") || n.includes("junior high")) return "middle";
  if (n.includes("high school") || n.includes("secondary")) return "high";
  return "other";
}
```
```js
// Fetch Maine schools data directly from NCES API
const url = "https://nces.ed.gov/opengis/rest/services/K12_School_Locations/EDGE_GEOCODE_PUBLICSCH_2324/MapServer/0/query";

const params = new URLSearchParams({
  where: "STFIP='23'",
  outFields: "NCESSCH,NAME,STREET,CITY,STATE,ZIP,LAT,LON,NMCNTY,LOCALE",
  f: "json",
  returnGeometry: "false"
});

let schools = [];

try {
  const response = await fetch(`${url}?${params}`);
  const data = await response.json();
  
  if (data.features && data.features.length > 0) {
    schools = data.features.map(feature => {
      const attrs = feature.attributes;
      return {
        id: attrs.NCESSCH || "",
        name: attrs.NAME || "Unknown School",
        type: determineSchoolType(attrs.NAME),  // Using name-based for now
        ownership: "public",
        lat: attrs.LAT || 0,
        lon: attrs.LON || 0,
        city: attrs.CITY || "",
        enrollment: null,
        address: attrs.STREET || "",
        county: attrs.NMCNTY || "",
        locale: attrs.LOCALE || ""
      };
    }).filter(school => school.lat !== 0 && school.lon !== 0);
  }
} catch (error) {
  console.error("Error fetching Maine schools data:", error);
  // Fallback sample data
  // schools = [
  //   {id: "230003000301", name: "Portland High School", type: "high", ownership: "public", lat: 43.6591, lon: -70.2568, city: "Portland", enrollment: 1200, address: "284 Cumberland Ave", county: "Cumberland", locale: "11"},
  //   {id: "230003000302", name: "Deering High School", type: "high", ownership: "public", lat: 43.6733, lon: -70.2903, city: "Portland", enrollment: 1100, address: "370 Stevens Ave", county: "Cumberland", locale: "11"},
  //   {id: "230162000650", name: "Yarmouth Elementary School", type: "elementary", ownership: "public", lat: 43.7979, lon: -70.1864, city: "Yarmouth", enrollment: 450, address: "101 McCartney St", county: "Cumberland", locale: "21"},
  //   {id: "230063000410", name: "Brunswick High School", type: "high", ownership: "public", lat: 43.9145, lon: -69.9653, city: "Brunswick", enrollment: 900, address: "116 Maquoit Rd", county: "Cumberland", locale: "12"},
  //   {id: "230024000180", name: "Bangor High School", type: "high", ownership: "public", lat: 44.8012, lon: -68.7712, city: "Bangor", enrollment: 1500, address: "885 Broadway", county: "Penobscot", locale: "12"},
  //   {id: "230078000460", name: "Lewiston High School", type: "high", ownership: "public", lat: 44.1009, lon: -70.2148, city: "Lewiston", enrollment: 1400, address: "156 East Ave", county: "Androscoggin", locale: "12"},
  //   {id: "230006000050", name: "Augusta Cony High School", type: "high", ownership: "public", lat: 44.3106, lon: -69.7795, city: "Augusta", enrollment: 700, address: "60 Pierce Dr", county: "Kennebec", locale: "13"},
  //   {id: "230015000130", name: "Biddeford High School", type: "high", ownership: "public", lat: 43.4926, lon: -70.4534, city: "Biddeford", enrollment: 950, address: "20 Maplewood Ave", county: "York", locale: "12"},
  //   {id: "230135000590", name: "Saco Middle School", type: "middle", ownership: "public", lat: 43.5009, lon: -70.4428, city: "Saco", enrollment: 550, address: "112 Buxton Rd", county: "York", locale: "21"},
  //   {id: "230003000305", name: "Reiche Elementary School", type: "elementary", ownership: "public", lat: 43.6615, lon: -70.2553, city: "Portland", enrollment: 350, address: "166 Brackett St", county: "Cumberland", locale: "11"}
  // ];
}
```

```js
// Create filters
const typeFilter = view(Inputs.checkbox(
  ["elementary", "middle", "high", "k-12", "elementary-middle", "middle-high", "special", "other"],
  {
    label: "School Type", 
    value: ["elementary", "middle", "high", "k-12", "elementary-middle", "middle-high", "special", "other"]
  }
));

const ownershipFilter = view(Inputs.checkbox(
  ["public", "private"],
  {label: "Ownership", value: ["public", "private"]}
));
```
```js
// Filter the data based on selections
const filteredSchools = schools.filter(d => 
  typeFilter.includes(d.type) && ownershipFilter.includes(d.ownership)
);
```
```js
// Count schools by type
function getGradeSpanCategory(type) {
  switch(type) {
    case "elementary":
    case "middle":
    case "high":
      return "Single Level";
    
    case "k-12":
    case "elementary-middle":
    case "middle-high":
      return "Multi Level";
    
    default:
      return "Other/Special";
  }
}
```

```js
// Filter the data based on selections
const filteredSchools = schools.filter(d => 
  typeFilter.includes(d.type) && ownershipFilter.includes(d.ownership)
);
```

---

## Summary Statistics

<div class="grid grid-cols-4" style="margin-bottom: 2rem;">
  <div class="card">
    <h2 style="font-size: 2.5rem; margin: 0;">${filteredSchools.length.toLocaleString()}</h2>
    <p style="color: #666; margin: 0.5rem 0 0 0;">Total Schools</p>
  </div>
  <div class="card">
    <h2 style="font-size: 2.5rem; margin: 0;">${filteredSchools.filter(d => d.ownership === 'public').length.toLocaleString()}</h2>
    <p style="color: #666; margin: 0.5rem 0 0 0;">Public Schools</p>
  </div>
  <div class="card">
    <h2 style="font-size: 2.5rem; margin: 0;">${filteredSchools.filter(d => d.ownership === 'private').length.toLocaleString()}</h2>
    <p style="color: #666; margin: 0.5rem 0 0 0;">Private Schools</p>
  </div>
  <div class="card">
    <h2 style="font-size: 2.5rem; margin: 0;">${d3.sum(filteredSchools, d => d.enrollment || 0).toLocaleString()}</h2>
    <p style="color: #666; margin: 0.5rem 0 0 0;">Total Enrollment</p>
  </div>
</div>
---

```js
// Create the map
const map = Plot.plot({
  width: 1000,
  height: 700,
  projection: {
    type: "albers",
    domain: {type: "MultiPoint", coordinates: filteredSchools.map(d => [d.lon, d.lat])}
  },
  color: {
    legend: true,
    domain: ["elementary", "middle", "high", "k-12", "elementary-middle", "middle-high", "special", "other"],
    range: [
      "#E31A1C",  // elementary = red
      "#33A02C",  // middle = green
      "#6A3D9A",  // high = purple
      "#FF7F00",  // k-12 = orange
      "#FB9A99",  // elementary-middle = pink
      "#B15928",  // middle-high = brown
      "#1F78B4",  // special = blue
      "#9498A0"   // other = gray
    ],
    label: "School Type"
  },
  marks: [
    // County boundaries
    Plot.geo(counties, {
      fill: "#fff",
      stroke: "#97BBF5",
      strokeWidth: 1.5
    }),
    
    // School points
    Plot.dot(filteredSchools, {
      x: "lon",
      y: "lat",
      r: 4,
      fill: "type",
      //stroke: d => d.ownership === "private" ? "#000" : null,
      //strokeWidth: 1.5,
      title: d => `${d.name}\n${d.city}, ME\n${d.type.charAt(0).toUpperCase() + d.type.slice(1)} • ${d.ownership.charAt(0).toUpperCase() + d.ownership.slice(1)}\nEnrollment: ${d.enrollment ? d.enrollment.toLocaleString() : 'N/A'}`,
      tip: true
    })
  ]
});

display(map);
```

---

## School Breakdown by Type

```js
// Summary table by type
const summary = d3.rollup(
  filteredSchools,
  v => ({
    count: v.length,
    public: v.filter(d => d.ownership === 'public').length,
    private: v.filter(d => d.ownership === 'private').length,
    enrollment: d3.sum(v, d => d.enrollment || 0)
  }),
  d => d.type
);

const summaryTable = Array.from(summary, ([type, stats]) => ({
  'School Type': type.split('-').map(word => 
    word.charAt(0).toUpperCase() + word.slice(1)
  ).join('-'),
  'Total': stats.count,
  'Public': stats.public,
  'Private': stats.private,
  'Total Enrollment': stats.enrollment.toLocaleString()
})).sort((a, b) => b.Total - a.Total);

display(Inputs.table(summaryTable));
```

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
