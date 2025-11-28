---
title: Background Information 
---

<div style="text-align: center;">

# Maine School Infrastructure Crisis
## Three Simultaneous Challenges Creating Unprecedented Opportunity

</div>

<div class="crisis-grid">
  <div class="crisis-card age">
    <div class="crisis-stat">68%</div>
    <div class="crisis-label">Schools Exceed 40-Year Life</div>
    <div class="crisis-detail">Average age: 54 years (built 1970)</div>
  </div>
  
  <div class="crisis-card hazards">
    <div class="crisis-stat">186</div>
    <div class="crisis-label">Unremediated Asbestos</div>
    <div class="crisis-detail">104 more unknown structural status</div>
  </div>
  
  <div class="crisis-card obsolescence">
    <div class="crisis-stat">114</div>
    <div class="crisis-label">Schools Closing/Consolidating</div>
    <div class="crisis-detail">Within next decade (19% of schools)</div>
  </div>
</div>

<div class="opportunity-box">
  <h3>MRLBA's Strategic Opportunity</h3>
  <p>The Maine Redevelopment Land Bank Authority can lead <strong>strategic land acquisition</strong> (114 schools = 5-40+ acre parcels), <strong>environmental remediation</strong> (186 asbestos sites), <strong>community revitalization</strong> (affordable housing, municipal facilities), and <strong>policy innovation</strong> (coordinate with Maine DOE for proactive planning).</p>
</div>

---

<details>
<summary><h2 style="display: inline; cursor: pointer;">Key Infrastructure Statistics <span style="font-size: 0.7em; font-weight: normal; color: #7f8c8d;">(Click to Expand)</span></h2></summary>

<div style="margin-top: 1rem;">

### The Data Story

```js
const comparisonStats = [
  {metric: "pK-8 Schools Average Age", value: 57, benchmark: 40, status: "43% over"},
  {metric: "Elementary Replacement Rate", value: 25, benchmark: 15, status: "67% higher"},
  {metric: "Overall Average Age", value: 54, benchmark: 40, status: "35% over"}
];
```

```js
Plot.plot({
  marginLeft: 220,
  marginRight: 100,
  x: {label: "Years", grid: true, domain: [0, 70]},
  y: {label: null},
  marks: [
    Plot.barX(comparisonStats, {x: "benchmark", y: "metric", fill: "#95a5a6", fillOpacity: 0.5}),
    Plot.barX(comparisonStats, {x: "value", y: "metric", fill: "#e74c3c"}),
    Plot.text(comparisonStats, {
      x: "value", 
      y: "metric", 
      text: d => `${d.value} years`, 
      dx: 8, 
      textAnchor: "start", 
      fontWeight: "bold",
      fill: "#ffffff"
    }),
    Plot.text(comparisonStats, {
      x: d => d.value + 5, 
      y: "metric", 
      text: "status", 
      dx: 15,
      textAnchor: "start",
      fill: "#c0392b", 
      fontSize: 12, 
      fontWeight: "bold"
    })
  ],
  height: 200,
  width: 800
})
```

**The Irony:** The Sinclair Act consolidated schools for efficiency in the 1950s-60s. Now, 70 years later, those consolidated schools need consolidation themselves—driven by infrastructure obsolescence, not enrollment growth.

</div>
</details>

---

<details>
<summary><h2 style="display: inline; cursor: pointer;">School Age Distribution <span style="font-size: 0.7em; font-weight: normal; color: #7f8c8d;">(Click to Expand)</span></h2></summary>

<div style="margin-top: 1rem;">

**594 public school buildings** with average age of **54 years** (constructed in 1970)

```js
const ageData = [
  {category: "20 years or less", schools: 73, percent: 12},
  {category: "21 to 40 years", schools: 118, percent: 20},
  {category: "41 to 60 years", schools: 152, percent: 26},
  {category: "61 to 80 years", schools: 194, percent: 33},
  {category: "Greater than 80 years", schools: 57, percent: 10}
];
```

```js
Plot.plot({
  marginLeft: 180,
  x: {label: "Number of Schools", grid: true},
  y: {label: null},
  color: {scheme: "Blues", legend: false},
  marks: [
    Plot.barX(ageData, {x: "schools", y: "category", fill: "percent", tip: true, title: d => `${d.schools} schools (${d.percent}%)`}),
    Plot.text(ageData, {x: "schools", y: "category", text: d => `${d.schools} (${d.percent}%)`, dx: 15, textAnchor: "start"})
  ],
  height: 300,
  width: 800
})
```

- **68%** of schools exceed 40-year equipment life expectancy
- **251 schools (42%)** are 41-80 years old (consolidation era)
- **57 schools (10%)** are over 80 years old (oldest: Whiting Village School, built 1804)

</div>
</details>

---

<details>
<summary><h2 style="display: inline; cursor: pointer;">School Features by Grade Range <span style="font-size: 0.7em; font-weight: normal; color: #7f8c8d;">(Click to Expand)</span></h2></summary>

<div style="margin-top: 1rem;">

```js
const schoolFeatures = [
  {category: "Elementary", schools: 274, enrollment: 249, age: 55, toReplace: 68, percentReplace: 25},
  {category: "Middle", schools: 79, enrollment: 377, age: 48, toReplace: 14, percentReplace: 18},
  {category: "High Schools", schools: 113, enrollment: 458, age: 54, toReplace: 16, percentReplace: 14},
  {category: "pK-8", schools: 92, enrollment: 187, age: 57, toReplace: 10, percentReplace: 11},
  {category: "pK-12 (All Grades)", schools: 9, enrollment: 170, age: 52, toReplace: 1, percentReplace: 11},
  {category: "CTE", schools: 27, enrollment: 353, age: 45, toReplace: 5, percentReplace: 19}
];
```

```js
Plot.plot({
  marginLeft: 70,
  marginRight: 40,
  marginBottom: 50,
  grid: true,
  x: {label: "Average Age (Years)"},
  y: {label: "Average Enrollment"},
  color: {label: "Grade Range", legend: true},
  r: {range: [5, 25]},
  marks: [
    Plot.dot(schoolFeatures, {
      x: "age", y: "enrollment", fill: "category", r: "schools",
      tip: true,
      title: d => `${d.category}\nSchools: ${d.schools}\nAvg Age: ${d.age} years\nAvg Enrollment: ${d.enrollment}\nTo Replace: ${d.toReplace} (${d.percentReplace}%)`
    }),
    Plot.text(schoolFeatures, {x: "age", y: "enrollment", text: "category", dy: -18, fontSize: 9})
  ],
  height: 400,
  width: 750
})
```

**Key Finding:** pK-8 schools have the oldest average age (57 years) and highest replacement rate (25% - 68 of 274 schools).

</div>
</details>

---

<details>
<summary><h2 style="display: inline; cursor: pointer;">Construction Timeline <span style="font-size: 0.7em; font-weight: normal; color: #7f8c8d;">(Click to Expand)</span></h2></summary>

<div style="margin-top: 1rem;">

**Peak Construction:** 1960s saw 116 schools built (highest decade). Average construction year: **1970**.

```js
const constructionData = [
  {decade: "1890", count: 9}, {decade: "1900", count: 6}, {decade: "1910", count: 7},
  {decade: "1920", count: 10}, {decade: "1930", count: 15}, {decade: "1940", count: 12},
  {decade: "1950", count: 87}, {decade: "1960", count: 116}, {decade: "1970", count: 86},
  {decade: "1980", count: 60}, {decade: "1990", count: 70}, {decade: "2000", count: 53},
  {decade: "2010", count: 44}, {decade: "2020", count: 23}
];
```

```js
Plot.plot({
  marginBottom: 50,
  x: {label: "Construction Year", tickRotate: -45},
  y: {label: "Number of Schools", grid: true},
  marks: [
    Plot.barY(constructionData, {x: "decade", y: "count", fill: "steelblue", tip: true}),
    Plot.ruleY([40], {stroke: "red", strokeDasharray: "4,4"}),
    Plot.text([{x: "2020", y: 42}], {x: "x", y: "y", text: ["40-year equipment life expectancy"], fill: "red", fontSize: 10, dy: -5})
  ],
  height: 400,
  width: 900
})
```

</div>
</details>

---

<details>
<summary><h2 style="display: inline; cursor: pointer;">Environmental & Structural Hazards <span style="font-size: 0.7em; font-weight: normal; color: #7f8c8d;">(Click to Expand)</span></h2></summary>

<div style="margin-top: 1rem;">

### Environmental Hazards

**Critical Finding:** Asbestos identified but not remediated in **186 schools (31%)**.

```js
const hazardData = [
  {hazard: "Asbestos", identified_remediated: 145, identified_not_remediated: 186, not_identified: 177, unknown: 86},
  {hazard: "Mold", identified_remediated: 97, identified_not_remediated: 5, not_identified: 116, unknown: 376},
  {hazard: "Air Quality", identified_remediated: 114, identified_not_remediated: 6, not_identified: 131, unknown: 343},
  {hazard: "Lead", identified_remediated: 50, identified_not_remediated: 12, not_identified: 90, unknown: 442},
  {hazard: "Radon", identified_remediated: 11, identified_not_remediated: 1, not_identified: 94, unknown: 488},
  {hazard: "PCBs", identified_remediated: 9, identified_not_remediated: 6, not_identified: 34, unknown: 545},
  {hazard: "PFAS", identified_remediated: 2, identified_not_remediated: 4, not_identified: 36, unknown: 552}
];
```

```js
const hazardStacked = hazardData.flatMap(d => [
  {hazard: d.hazard, status: "Identified & Remediated", value: d.identified_remediated, order: 1},
  {hazard: d.hazard, status: "Identified & Not Remediated", value: d.identified_not_remediated, order: 2},
  {hazard: d.hazard, status: "Not Identified", value: d.not_identified, order: 3},
  {hazard: d.hazard, status: "Unknown", value: d.unknown, order: 4}
]);
```

```js
Plot.plot({
  marginLeft: 100,
  x: {label: "Number of Schools", grid: true},
  y: {label: null},
  color: {
    domain: ["Identified & Remediated", "Identified & Not Remediated", "Not Identified", "Unknown"],
    range: ["#2ecc71", "#e74c3c", "#f39c12", "#95a5a6"],
    legend: true
  },
  marks: [
    Plot.barX(hazardStacked, Plot.stackX({
      x: "value", y: "hazard", fill: "status", order: "order",
      tip: true, title: d => `${d.hazard}\n${d.status}: ${d.value} schools`
    }))
  ],
  height: 350,
  width: 900
})
```

### Structural Deficiencies

**65 schools (11%)** have documented structural deficiencies; **104 (18%)** have unknown status.

```js 
const deficiencyData = [
  {type: "Roof Load Capacity", count: 30, percent: 5},
  {type: "Wall Stress", count: 28, percent: 5},
  {type: "Foundation", count: 11, percent: 2},
  {type: "Column Stress", count: 9, percent: 2},
  {type: "Floor Load Capacity", count: 8, percent: 1},
  {type: "Unknown", count: 104, percent: 18}
];
```

```js
Plot.plot({
  color: {scheme: "Spectral", legend: true},
  marks: [
    Plot.barY(deficiencyData, {x: "type", y: "count", fill: "type", tip: true, title: d => `${d.type}\n${d.count} schools (${d.percent}%)`}),
    Plot.text(deficiencyData, {x: "type", y: "count", text: d => `${d.count}\n(${d.percent}%)`, dy: -10, fontSize: 11})
  ],
  x: {label: null, tickRotate: -20},
  y: {label: "Number of Schools", grid: true},
  marginBottom: 80,
  height: 400,
  width: 900
})
```

</div>
</details>

---

<details>
<summary><h2 style="display: inline; cursor: pointer;">Expected Actions by County <span style="font-size: 0.7em; font-weight: normal; color: #7f8c8d;">(Click to Expand)</span></h2></summary>

<div style="margin-top: 1rem;">

**76%** of schools will be maintained, **19%** require renovation/addition, **19%** face closure/consolidation/replacement (next 10 years).

```js
const countyData = [
  {county: "Androscoggin", maintain: 33, renovate: 7, consolidate: 1, replace: 1, close: 0, total: 36},
  {county: "Aroostook", maintain: 27, renovate: 18, consolidate: 1, replace: 4, close: 1, total: 42},
  {county: "Cumberland", maintain: 66, renovate: 37, consolidate: 7, replace: 11, close: 3, total: 94},
  {county: "Franklin", maintain: 13, renovate: 1, consolidate: 4, replace: 0, close: 0, total: 17},
  {county: "Hancock", maintain: 31, renovate: 21, consolidate: 0, replace: 3, close: 0, total: 35},
  {county: "Kennebec", maintain: 35, renovate: 5, consolidate: 7, replace: 8, close: 2, total: 52},
  {county: "Knox", maintain: 20, renovate: 12, consolidate: 0, replace: 0, close: 0, total: 21},
  {county: "Lincoln", maintain: 18, renovate: 6, consolidate: 3, replace: 2, close: 0, total: 18},
  {county: "Oxford", maintain: 24, renovate: 9, consolidate: 3, replace: 4, close: 5, total: 31},
  {county: "Penobscot", maintain: 42, renovate: 36, consolidate: 15, replace: 6, close: 4, total: 69},
  {county: "Piscataquis", maintain: 8, renovate: 3, consolidate: 1, replace: 0, close: 0, total: 8},
  {county: "Sagadahoc", maintain: 16, renovate: 5, consolidate: 0, replace: 2, close: 1, total: 18},
  {county: "Somerset", maintain: 25, renovate: 5, consolidate: 6, replace: 6, close: 4, total: 31},
  {county: "Waldo", maintain: 22, renovate: 1, consolidate: 8, replace: 1, close: 0, total: 26},
  {county: "Washington", maintain: 31, renovate: 15, consolidate: 0, replace: 1, close: 2, total: 35},
  {county: "York", maintain: 43, renovate: 16, consolidate: 1, replace: 7, close: 2, total: 61}
];
```

```js
const countyStacked = countyData.flatMap(d => [
  {county: d.county, action: "Maintain", value: d.maintain, order: 1},
  {county: d.county, action: "Renovate", value: d.renovate, order: 2},
  {county: d.county, action: "Consolidate", value: d.consolidate, order: 3},
  {county: d.county, action: "Replace", value: d.replace, order: 4},
  {county: d.county, action: "Close", value: d.close, order: 5}
]);
```

```js
Plot.plot({
  marginLeft: 100,
  x: {label: "Number of Schools", grid: true},
  y: {label: "County", domain: countyData.map(d => d.county).reverse()},
  color: {
    domain: ["Maintain", "Renovate", "Consolidate", "Replace", "Close"],
    range: ["#3498db", "#2ecc71", "#f39c12", "#e67e22", "#e74c3c"],
    legend: true
  },
  marks: [
    Plot.barX(countyStacked, Plot.stackX({
      x: "value", y: "county", fill: "action", order: "order",
      tip: true,
      title: d => {
        const county = countyData.find(c => c.county === d.county);
        return `${d.county} County (Total: ${county.total})\n${d.action}: ${d.value}`;
      }
    }))
  ],
  height: 500,
  width: 900
})
```

**Key Findings:**
- **Penobscot County:** Largest challenge (69 schools) - 15 consolidations, 6 replacements, 4 closures
- **Cumberland County:** 94 schools, better funding capacity (37 renovations planned)
- **Rural counties** (Franklin, Knox, Piscataquis): Fewer schools but limited financial capacity

**MRLBA Opportunity:** Rural closures = challenges (limited redevelopment markets) + opportunities (affordable land for regional projects).

</div>
</details>

---

<details>
<summary><h2 style="display: inline; cursor: pointer;">Historical Context: The Sinclair Act Legacy <span style="font-size: 0.7em; font-weight: normal; color: #7f8c8d;">(Click to Expand)</span></h2></summary>

<div style="margin-top: 1rem;">

### Timeline: From Baby Boom to Infrastructure Crisis

```js
const timelineData = [
  {year: 1945, event: "Post-WWII Baby Boom Begins", type: "demographic"},
  {year: 1950, event: "Enrollment Growth Accelerates", type: "demographic"},
  {year: 1957, event: "Sinclair Act Passed", type: "policy"},
  {year: 1960, event: "Peak School Construction Starts", type: "construction"},
  {year: 1970, event: "Average School Built (54 years ago)", type: "construction"},
  {year: 1980, event: "Consolidation Era Ends", type: "construction"},
  {year: 2010, event: "Schools Exceed 40-Year Life", type: "crisis"},
  {year: 2025, event: "68% of Schools Past Life Expectancy", type: "crisis"},
  {year: 2035, event: "114 Schools Slated for Closure", type: "future"}
];
```

```js
Plot.plot({
  marginTop: 60,
  marginBottom: 80,
  x: {domain: [1940, 2040], label: "Year", grid: true},
  y: {domain: [-1, 1], axis: null},
  color: {
    domain: ["demographic", "policy", "construction", "crisis", "future"],
    range: ["#3498db", "#9b59b6", "#2ecc71", "#e74c3c", "#95a5a6"],
    legend: true
  },
  marks: [
    Plot.ruleY([0], {stroke: "#ddd", strokeWidth: 3}),
    Plot.dot(timelineData, {x: "year", y: 0, r: 8, fill: "type", stroke: "white", strokeWidth: 2}),
    Plot.text(timelineData, {
      x: "year",
      y: d => d.year % 2 === 0 ? 0.3 : -0.3,
      text: "event", fontSize: 10, lineWidth: 15,
      textAnchor: "middle",
      dy: d => d.year % 2 === 0 ? 15 : -15
    })
  ],
  height: 300,
  width: 1000
})
```

### The Sinclair Act of 1957

The Act fundamentally reshaped Maine's educational landscape by mandating consolidation of small, rural districts into larger School Administrative Districts (SADs).

**Four Convergent Drivers:**

```js
const driverData = [
  {driver: "Population Growth", impact: 95},
  {driver: "District Consolidation", impact: 100},
  {driver: "Improved Infrastructure", impact: 85},
  {driver: "Modern Facilities", impact: 90}
];
```

```js
Plot.plot({
  marginLeft: 200,
  x: {label: "Relative Impact", domain: [0, 100], grid: true},
  y: {label: null},
  color: {scheme: "Blues"},
  marks: [
    Plot.barX(driverData, {x: "impact", y: "driver", fill: "impact", tip: true}),
    Plot.text(driverData, {x: "impact", y: "driver", text: d => `${d.impact}%`, textAnchor: "end", dx: -5, fill: "white", fontWeight: "bold"})
  ],
  height: 250,
  width: 800
})
```

1. **Population Growth:** Post-WWII baby boom created massive enrollment increases (1950-1970)
2. **District Consolidation:** Sinclair Act required merging small districts into regional SADs, creating immediate need for larger buildings (1957-1980: hundreds of small schools replaced)
3. **Improved Infrastructure:** Better roads and school buses made centralized schools practical
4. **Modern Facilities:** New schools featured labs, shops, gyms, auditoriums—unavailable in older buildings

### The Legacy: A 50-Year Reckoning

The building boom created infrastructure challenges 50-60 years later. Success in creating hundreds of modern schools means they're now simultaneously reaching end-of-life.

<div class="legacy-comparison">
  <div class="legacy-era era-1">
    <h4>1957-1980: First Wave</h4>
    <p><strong>594 schools built</strong></p>
    <p>Age: New (0 years)</p>
    <p>Condition: Modern</p>
    <p>Action: <span class="action">Consolidation</span></p>
    <p>Driver: Enrollment growth</p>
    <p class="outcome success">Outcome: Efficiency achieved</p>
  </div>
  
  <div class="legacy-era era-2">
    <h4>2025: Current State</h4>
    <p><strong>594 schools aging</strong></p>
    <p>Age: 54 years old</p>
    <p>Condition: 68% past life</p>
    <p>Action: <span class="action crisis">Maintenance struggle</span></p>
    <p>Driver: Deferred investment</p>
    <p class="outcome crisis">Outcome: Infrastructure crisis</p>
  </div>
  
  <div class="legacy-era era-3">
    <h4>2025-2035: Second Wave</h4>
    <p><strong>114 schools closing</strong></p>
    <p>Age: 60+ years</p>
    <p>Condition: Beyond repair</p>
    <p>Action: <span class="action">Consolidation</span></p>
    <p>Driver: Obsolescence</p>
    <p class="outcome warning">Outcome: History repeats</p>
  </div>
</div>

<p style="text-align: center; margin-top: 2rem; font-style: italic; color: #666;">
  <strong>50-60 years</strong> between waves → <strong>10 years</strong> of upcoming change
</p>

</div>
</details>

---

<style>
  .crisis-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 1.5rem;
    margin: 2rem 0;
  }

  .crisis-card {
    background: white;
    border: 3px solid;
    border-radius: 12px;
    padding: 2rem;
    text-align: center;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
  }

  .crisis-card.age { border-color: #3498db; }
  .crisis-card.hazards { border-color: #e74c3c; }
  .crisis-card.obsolescence { border-color: #f39c12; }

  .crisis-stat {
    font-size: 4rem;
    font-weight: bold;
    margin: 1rem 0;
  }

  .crisis-card.age .crisis-stat { color: #3498db; }
  .crisis-card.hazards .crisis-stat { color: #e74c3c; }
  .crisis-card.obsolescence .crisis-stat { color: #f39c12; }

  .crisis-label {
    font-size: 1.2rem;
    font-weight: 600;
    color: #2c3e50;
    margin-bottom: 0.5rem;
  }

  .crisis-detail {
    font-size: 0.95rem;
    color: #7f8c8d;
  }

  .opportunity-box {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 2rem;
    border-radius: 12px;
    margin: 2rem 0;
    box-shadow: 0 10px 25px rgba(0,0,0,0.2);
  }

  .opportunity-box h3 {
    margin-top: 0;
    font-size: 1.8rem;
    color: white;
  }

  .opportunity-box > p {
    font-size: 1.1rem;
    line-height: 1.7;
    margin-bottom: 1.5rem;
  }

  .opportunity-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 1.5rem;
    margin-top: 1.5rem;
  }

  .opportunity-item {
    background: rgba(255,255,255,0.15);
    padding: 1.5rem;
    border-radius: 8px;
    border-left: 4px solid rgba(255,255,255,0.5);
  }

  .opportunity-item strong {
    display: block;
    font-size: 1.1rem;
    margin-bottom: 0.5rem;
    color: #fff;
  }

  .opportunity-item p {
    margin: 0;
    line-height: 1.6;
    font-size: 0.95rem;
    color: rgba(255,255,255,0.9);
  }

  details {
    background: white;
    border: 2px solid;
    border-radius: 12px;
    padding: 1rem;
    margin: 1.5rem auto;
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    max-width: 1200px;
  }

  details:nth-of-type(1) { border-color: #3498db; }
  details:nth-of-type(2) { border-color: #9b59b6; }
  details:nth-of-type(3) { border-color: #e74c3c; }
  details:nth-of-type(4) { border-color: #f39c12; }
  details:nth-of-type(5) { border-color: #16a085; }
  details:nth-of-type(6) { border-color: #2ecc71; }
  details:nth-of-type(7) { border-color: #e67e22; }

  details summary {
    cursor: pointer;
    font-weight: 600;
    color: #2c3e50;
    padding: 0.5rem;
    user-select: none;
    text-align: center;
  }

  details summary:hover {
    color: inherit;
    opacity: 0.8;
  }

  details:nth-of-type(1) summary:hover { color: #3498db; }
  details:nth-of-type(2) summary:hover { color: #9b59b6; }
  details:nth-of-type(3) summary:hover { color: #e74c3c; }
  details:nth-of-type(4) summary:hover { color: #f39c12; }
  details:nth-of-type(5) summary:hover { color: #16a085; }
  details:nth-of-type(6) summary:hover { color: #2ecc71; }
  details:nth-of-type(7) summary:hover { color: #e67e22; }

  details[open] summary {
    border-bottom: 2px solid;
    margin-bottom: 1rem;
    padding-bottom: 1rem;
  }

  details:nth-of-type(1)[open] summary { border-bottom-color: #3498db; }
  details:nth-of-type(2)[open] summary { border-bottom-color: #9b59b6; }
  details:nth-of-type(3)[open] summary { border-bottom-color: #e74c3c; }
  details:nth-of-type(4)[open] summary { border-bottom-color: #f39c12; }
  details:nth-of-type(5)[open] summary { border-bottom-color: #16a085; }
  details:nth-of-type(6)[open] summary { border-bottom-color: #2ecc71; }
  details:nth-of-type(7)[open] summary { border-bottom-color: #e67e22; }

  details > div {
    padding: 1rem 0;
    text-align: center;
  }

  details > div > * {
    text-align: left;
    margin-left: auto;
    margin-right: auto;
  }

  details h3, details h4 {
    text-align: center;
  }

  .legacy-comparison {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 1.5rem;
    margin: 2rem 0;
  }

  .legacy-era {
    background: white;
    border: 3px solid;
    border-radius: 12px;
    padding: 1.5rem;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
  }

  .legacy-era.era-1 { border-color: #3498db; }
  .legacy-era.era-2 { border-color: #e74c3c; }
  .legacy-era.era-3 { border-color: #f39c12; }

  .legacy-era h4 {
    margin-top: 0;
    font-size: 1.2rem;
    color: #2c3e50;
  }

  .legacy-era p {
    margin: 0.5rem 0;
    color: #555;
  }

  .legacy-era .action {
    font-weight: bold;
    color: #2c3e50;
  }

  .legacy-era .action.crisis {
    color: #e74c3c;
  }

  .legacy-era .outcome {
    font-weight: bold;
    font-size: 1.05rem;
    margin-top: 1rem;
  }

  .legacy-era .outcome.success { color: #2ecc71; }
  .legacy-era .outcome.crisis { color: #e74c3c; }
  .legacy-era .outcome.warning { color: #f39c12; }

  h1 {
    color: #2c3e50;
    font-size: 2.5rem;
    margin-bottom: 0.5rem;
    text-align: center;
  }

  .subtitle {
    font-size: 1.2rem;
    color: #7f8c8d;
    font-style: italic;
    margin-bottom: 2rem;
    text-align: center;
  }
</style>