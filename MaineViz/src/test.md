---
title: Background Information 
---

<div class="executive-summary">
  <h1>Maine School Infrastructure Crisis</h1>
  <h2 class="subtitle-white">Three Simultaneous Challenges Creating Unprecedented Opportunity</h2>
  
  <h3>Executive Summary</h3>
  <p>Maine faces a converging infrastructure crisis that presents unprecedented opportunities for strategic intervention. This page provides comprehensive background on the scale and nature of the challenges facing Maine's school system.</p>
  
  <div class="summary-stats">
    <div class="summary-stat-item">
      <span class="summary-number">68%</span>
      <span class="summary-label">of schools exceed 40-year life expectancy</span>
    </div>
    <div class="summary-stat-item">
      <span class="summary-number">186</span>
      <span class="summary-label">schools have unremediated asbestos</span>
    </div>
    <div class="summary-stat-item">
      <span class="summary-number">114</span>
      <span class="summary-label">schools closing/consolidating in next decade</span>
    </div>
  </div>
  
  <p class="summary-cta">The Maine Redevelopment Land Bank Authority (MRLBA) can lead strategic land acquisition, environmental remediation, community revitalization, and policy innovation to transform this crisis into opportunity. Click topics below to explore detailed background information.</p>
</div>

---

## Select Topics to View

<div class="topic-selector">
  <p class="selector-instructions">Click on any topic below to jump to that section</p>
  
  <div class="topic-grid">
    <a href="#infrastructure" class="topic-card" style="border-color: #3498db;">
      <div class="topic-title">Key Infrastructure Statistics</div>
      <div class="topic-description">Critical metrics on school age and condition</div>
    </a>
    
    <a href="#age" class="topic-card" style="border-color: #9b59b6;">
      <div class="topic-title">School Age Distribution</div>
      <div class="topic-description">How old are Maine's schools?</div>
    </a>
    
    <a href="#features" class="topic-card" style="border-color: #e74c3c;">
      <div class="topic-title">School Features by Grade Range</div>
      <div class="topic-description">Analysis by elementary, middle, and high schools</div>
    </a>
    
    <a href="#construction" class="topic-card" style="border-color: #f39c12;">
      <div class="topic-title">Construction Timeline</div>
      <div class="topic-description">When were schools built?</div>
    </a>
    
    <a href="#hazards" class="topic-card" style="border-color: #16a085;">
      <div class="topic-title">Environmental & Structural Hazards</div>
      <div class="topic-description">Asbestos, mold, and structural issues</div>
    </a>
    
    <a href="#county" class="topic-card" style="border-color: #2ecc71;">
      <div class="topic-title">Expected Actions by County</div>
      <div class="topic-description">Maintenance, renovation, and closure plans</div>
    </a>
    
    <a href="#history" class="topic-card" style="border-color: #e67e22;">
      <div class="topic-title">Historical Context: The Sinclair Act</div>
      <div class="topic-description">How did we get here?</div>
    </a>
  </div>
</div>

---

```js
// Data: Comparison statistics for school infrastructure metrics
const comparisonStats = [
  {metric: "pK-8 Schools Average Age", value: 57, benchmark: 40, status: "43% over"},
  {metric: "Elementary Replacement Rate", value: 25, benchmark: 15, status: "67% higher"},
  {metric: "Overall Average Age", value: 54, benchmark: 40, status: "35% over"}
];
```

```js
// Data: School age distribution across 5 categories
const ageData = [
  {category: "20 years or less", schools: 73, percent: 12},
  {category: "21 to 40 years", schools: 118, percent: 20},
  {category: "41 to 60 years", schools: 152, percent: 26},
  {category: "61 to 80 years", schools: 194, percent: 33},
  {category: "Greater than 80 years", schools: 57, percent: 10}
];
```

```js
// Data: School features broken down by grade range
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
// Data: Number of schools built per decade from 1890 to 2020
const constructionData = [
  {decade: "1890", count: 9}, {decade: "1900", count: 6}, {decade: "1910", count: 7},
  {decade: "1920", count: 10}, {decade: "1930", count: 15}, {decade: "1940", count: 12},
  {decade: "1950", count: 87}, {decade: "1960", count: 116}, {decade: "1970", count: 86},
  {decade: "1980", count: 60}, {decade: "1990", count: 70}, {decade: "2000", count: 53},
  {decade: "2010", count: 44}, {decade: "2020", count: 23}
];
```

```js
// Data: Environmental hazards and their remediation status
const hazardData = [
  {hazard: "Asbestos", identified_remediated: 145, identified_not_remediated: 186, not_identified: 177, unknown: 86},
  {hazard: "Mold", identified_remediated: 97, identified_not_remediated: 5, not_identified: 116, unknown: 376},
  {hazard: "Air Quality", identified_remediated: 114, identified_not_remediated: 6, not_identified: 131, unknown: 343},
  {hazard: "Lead", identified_remediated: 50, identified_not_remediated: 12, not_identified: 90, unknown: 442},
  {hazard: "Radon", identified_remediated: 11, identified_not_remediated: 1, not_identified: 94, unknown: 488},
  {hazard: "PCBs", identified_remediated: 9, identified_not_remediated: 6, not_identified: 34, unknown: 545},
  {hazard: "PFAS", identified_remediated: 2, identified_not_remediated: 4, not_identified: 36, unknown: 552}
];

const hazardStacked = hazardData.flatMap(d => [
  {hazard: d.hazard, status: "Identified & Remediated", value: d.identified_remediated, order: 1},
  {hazard: d.hazard, status: "Identified & Not Remediated", value: d.identified_not_remediated, order: 2},
  {hazard: d.hazard, status: "Not Identified", value: d.not_identified, order: 3},
  {hazard: d.hazard, status: "Unknown", value: d.unknown, order: 4}
]);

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
// Data: Expected actions by county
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

const countyStacked = countyData.flatMap(d => [
  {county: d.county, action: "Maintain", value: d.maintain, order: 1},
  {county: d.county, action: "Renovate", value: d.renovate, order: 2},
  {county: d.county, action: "Consolidate", value: d.consolidate, order: 3},
  {county: d.county, action: "Replace", value: d.replace, order: 4},
  {county: d.county, action: "Close", value: d.close, order: 5}
]);
```

```js
// Data: Historical timeline events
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

const driverData = [
  {driver: "Population Growth", impact: 95},
  {driver: "District Consolidation", impact: 100},
  {driver: "Improved Infrastructure", impact: 85},
  {driver: "Modern Facilities", impact: 90}
];
```

---

<div id="infrastructure" class="section-container infra-stats">
  <h2>Key Infrastructure Statistics</h2>
  <h3>The Data Story</h3>
  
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

  <p><strong>The Irony:</strong> The Sinclair Act consolidated schools for efficiency in the 1950s-60s. Now, 70 years later, those consolidated schools need consolidation themselves - driven by infrastructure obsolescence, not enrollment growth.</p>
</div>

---

<div id="age" class="section-container age-dist">
  <h2>School Age Distribution</h2>
  <p><strong>594 public school buildings</strong> with average age of <strong>54 years</strong> (constructed in 1970)</p>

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

  <ul>
    <li><strong>68%</strong> of schools exceed 40-year equipment life expectancy</li>
    <li><strong>251 schools (42%)</strong> are 41-80 years old (consolidation era)</li>
    <li><strong>57 schools (10%)</strong> are over 80 years old (oldest: Whiting Village School, built 1804)</li>
  </ul>
</div>

---

<div id="features" class="section-container school-features">
  <h2>School Features by Grade Range</h2>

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

  <p><strong>Key Finding:</strong> pK-8 schools have the oldest average age (57 years) and highest replacement rate (25% - 68 of 274 schools).</p>
</div>

---

<div id="construction" class="section-container construction">
  <h2>Construction Timeline</h2>
  <p><strong>Peak Construction:</strong> 1960s saw 116 schools built (highest decade). Average construction year: <strong>1970</strong>.</p>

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

---

<div id="hazards" class="section-container hazards">
  <h2>Environmental & Structural Hazards</h2>
  <h3>Environmental Hazards</h3>
  <p><strong>Critical Finding:</strong> Asbestos identified but not remediated in <strong>186 schools (31%)</strong>.</p>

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

  <h3 style="margin-top: 2rem;">Structural Deficiencies</h3>
  <p><strong>65 schools (11%)</strong> have documented structural deficiencies; <strong>104 (18%)</strong> have unknown status.</p>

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

---

<div id="county" class="section-container county-actions">
  <h2>Expected Actions by County</h2>
  <p><strong>76%</strong> of schools will be maintained, <strong>19%</strong> require renovation/addition, <strong>19%</strong> face closure/consolidation/replacement (next 10 years).</p>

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

  <div style="margin-top: 1.5rem;">
    <h4>Key Findings:</h4>
    <ul>
      <li><strong>Penobscot County:</strong> Largest challenge (69 schools) - 15 consolidations, 6 replacements, 4 closures</li>
      <li><strong>Cumberland County:</strong> 94 schools, better funding capacity (37 renovations planned)</li>
      <li><strong>Rural counties</strong> (Franklin, Knox, Piscataquis): Fewer schools but limited financial capacity</li>
    </ul>
    <p><strong>MRLBA Opportunity:</strong> Rural closures = challenges (limited redevelopment markets) + opportunities (affordable land for regional projects).</p>
  </div>
</div>

---

<div id="history" class="section-container history">
  <h2>Historical Context: The Sinclair Act Legacy</h2>
  <h3>Timeline: From Baby Boom to Infrastructure Crisis</h3>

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

  <div style="margin-top: 2rem;">
    <h3>The Sinclair Act of 1957</h3>
    <p>The Act fundamentally reshaped Maine's educational landscape by mandating consolidation of small, rural districts into larger School Administrative Districts (SADs).</p>
    <h4>Four Convergent Drivers:</h4>
  </div>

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

  <div style="margin-top: 2rem;">
    <ol>
      <li><strong>Population Growth:</strong> Post-WWII baby boom created massive enrollment increases (1950-1970)</li>
      <li><strong>District Consolidation:</strong> Sinclair Act required merging small districts into regional SADs, creating immediate need for larger buildings (1957-1980: hundreds of small schools replaced)</li>
      <li><strong>Improved Infrastructure:</strong> Better roads and school buses made centralized schools practical</li>
      <li><strong>Modern Facilities:</strong> New schools featured labs, shops, gyms, auditoriums - unavailable in older buildings</li>
    </ol>
    
    <h3>The Legacy: A 50-Year Reckoning</h3>
    <p>The building boom created infrastructure challenges 50-60 years later. Success in creating hundreds of modern schools means they're now simultaneously reaching end-of-life.</p>
    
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
      <strong>50-60 years</strong> between waves to <strong>10 years</strong> of upcoming change
    </p>
  </div>
</div>

---

<style>
  body, main {
    max-width: 1400px;
    margin: 0 auto;
    padding: 0 1rem;
    text-align: center;
  }

  html {
    scroll-behavior: smooth;
  }

  .executive-summary {
    background: #5b7ec8;
    color: white;
    padding: 2.5rem 2rem;
    border-radius: 16px;
    margin: 2rem auto;
    max-width: 1000px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    text-align: center;
  }

  .executive-summary h1 {
    margin: 0 0 0.5rem 0;
    font-size: 2.5rem;
    color: white;
    text-align: center;
  }

  .subtitle-white {
    font-size: 1.2rem;
    color: rgba(255,255,255,0.9);
    font-style: italic;
    margin: 0 0 2rem 0;
    text-align: center;
  }

  .executive-summary h3 {
    margin: 2rem 0 1rem 0;
    font-size: 2rem;
    color: white;
  }

  .executive-summary > p {
    font-size: 1.1rem;
    line-height: 1.7;
    margin-bottom: 2rem;
    color: rgba(255,255,255,0.95);
  }

  .summary-stats {
    display: flex;
    justify-content: center;
    gap: 3rem;
    margin: 2rem 0;
    flex-wrap: wrap;
  }

  .summary-stat-item {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 0.5rem;
  }

  .summary-number {
    font-size: 3.5rem;
    font-weight: bold;
    color: #FFD700;
    line-height: 1;
  }

  .summary-label {
    font-size: 0.95rem;
    color: rgba(255,255,255,0.9);
    max-width: 200px;
    line-height: 1.3;
  }

  .summary-cta {
    font-size: 1.05rem;
    line-height: 1.7;
    margin-top: 2rem;
    margin-bottom: 0;
    padding-top: 2rem;
    border-top: 2px solid rgba(255,255,255,0.3);
    color: rgba(255,255,255,0.95);
  }

  .topic-selector {
    margin: 2rem auto 4rem auto;
    max-width: 1200px;
  }

  .selector-instructions {
    font-size: 1.15rem;
    color: #555;
    margin-bottom: 2rem;
    text-align: center;
    font-weight: 500;
  }

  .topic-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
    gap: 1.5rem;
    margin: 0 auto;
  }

  .topic-card {
    display: block;
    background: white;
    border: 3px solid;
    border-radius: 12px;
    padding: 1.75rem 1.5rem;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: 0 3px 10px rgba(0,0,0,0.1);
    text-align: center;
    text-decoration: none;
    color: inherit;
  }

  .topic-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 20px rgba(0,0,0,0.15);
  }

  .topic-card:active {
    transform: translateY(-2px);
  }

  .topic-title {
    font-size: 1.3rem;
    font-weight: bold;
    color: #2c3e50;
    margin-bottom: 0.75rem;
    line-height: 1.3;
  }

  .topic-description {
    font-size: 1rem;
    color: #666;
    line-height: 1.5;
  }

  .section-container {
    background: white;
    border: 3px solid;
    border-radius: 12px;
    padding: 2.5rem;
    margin: 3rem auto;
    max-width: 1200px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    scroll-margin-top: 2rem;
  }

  .section-container.infra-stats { border-color: #3498db; }
  .section-container.age-dist { border-color: #9b59b6; }
  .section-container.school-features { border-color: #e74c3c; }
  .section-container.construction { border-color: #f39c12; }
  .section-container.hazards { border-color: #16a085; }
  .section-container.county-actions { border-color: #2ecc71; }
  .section-container.history { border-color: #e67e22; }

  .section-container h2 {
    margin-top: 0;
    color: #2c3e50;
    font-size: 2rem;
  }

  .section-container h3 {
    color: #2c3e50;
    margin-top: 2rem;
  }

  .section-container h4 {
    color: #2c3e50;
    margin-top: 1.5rem;
  }

  .legacy-comparison {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 1.5rem;
    margin: 2rem 0;
    text-align: left;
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

  ul, ol {
    text-align: left;
    max-width: 900px;
    margin-left: auto;
    margin-right: auto;
  }

  p {
    text-align: left;
    max-width: 900px;
    margin-left: auto;
    margin-right: auto;
  }

  .section-container p,
  .section-container ul,
  .section-container ol {
    text-align: left;
  }

  @media (max-width: 768px) {
    .summary-stats {
      flex-direction: column;
      gap: 2rem;
    }
    
    .topic-grid {
      grid-template-columns: 1fr;
    }
  }
</style>