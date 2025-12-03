---
title: Maine School Infrastructure Background Information
---
```js
const palette = {
  color1: "#FBB4AE", // Pastel red
  color2: "#B3CDE3", // Pastel blue
  color3: "#E6F5C9", // Pastel green
  color4: "#DECBE4", // Pastel purple
  color5: "#FED9A6", // Pastel orange
  color6: "#FDDAEC", // Pastel pink
  color7: "#B3E2CD"  // Pastel teal
};

const sectionColors = {
  "Infrastructure Statistics": palette.color1,
  "Age Distribution": palette.color2,
  "Grade Range Analysis": palette.color3,
  "Construction Timeline": palette.color4,
  "Environmental Hazards": palette.color5,
  "County Actions": palette.color6,
  "Historical Context": palette.color7
};
```

# Maine School Infrastructure Crisis Background Information

Three Simultaneous Challenges Creating Unprecedented Opportunity

---


<div class="hero-stats">
  <div class="stat" style="background: #E3F2FD;">
    <div class="stat-number" style="color: #D32F2F;">68%</div>
    <div class="stat-label">Schools exceed 40-year life expectancy</div>
  </div>
  <div class="stat" style="background: #E3F2FD;">
    <div class="stat-number" style="color: #D32F2F;">186</div>
    <div class="stat-label">Schools with unremediated asbestos</div>
  </div>
  <div class="stat" style="background: #E3F2FD;">
    <div class="stat-number" style="color: #D32F2F;">114</div>
    <div class="stat-label">Schools closing in next decade</div>
  </div>
</div>


Maine faces a converging infrastructure crisis that presents unprecedented opportunities for strategic intervention. This page provides comprehensive background on the scale and nature of the challenges facing Maine's school system.

The Maine Redevelopment Land Bank Authority (MRLBA) can lead strategic land acquisition, environmental remediation, community revitalization, and policy innovation to transform this crisis into opportunity. Select topics below to explore detailed background information.

---
```js
const selectedSections = view(Inputs.checkbox([
  "Infrastructure Statistics",
  "Age Distribution",
  "Grade Range Analysis",
  "Construction Timeline",
  "Environmental Hazards",
  "County Actions",
  "Historical Context"
], {value: [], label: "Select sections to explore:"}));
```
```js
const comparisonStats = [
  {metric: "pK-8 Schools Average Age", value: 57, benchmark: 40, status: "43% over"},
  {metric: "Elementary Replacement Rate", value: 25, benchmark: 15, status: "67% higher"},
  {metric: "Overall Average Age", value: 54, benchmark: 40, status: "35% over"}
];

const ageData = [
  {category: "20 years or less", schools: 73, percent: 12},
  {category: "21 to 40 years", schools: 118, percent: 20},
  {category: "41 to 60 years", schools: 152, percent: 26},
  {category: "61 to 80 years", schools: 194, percent: 33},
  {category: "Greater than 80 years", schools: 57, percent: 10}
];

const schoolFeatures = [
  {category: "Elementary", schools: 274, enrollment: 249, age: 55, toReplace: 68, percentReplace: 25},
  {category: "Middle", schools: 79, enrollment: 377, age: 48, toReplace: 14, percentReplace: 18},
  {category: "High Schools", schools: 113, enrollment: 458, age: 54, toReplace: 16, percentReplace: 14},
  {category: "pK-8", schools: 92, enrollment: 187, age: 57, toReplace: 10, percentReplace: 11},
  {category: "pK-12", schools: 9, enrollment: 170, age: 52, toReplace: 1, percentReplace: 11},
  {category: "CTE", schools: 27, enrollment: 353, age: 45, toReplace: 5, percentReplace: 19}
];

const constructionData = [
  {decade: 1890, count: 9}, {decade: 1900, count: 6}, {decade: 1910, count: 7},
  {decade: 1920, count: 10}, {decade: 1930, count: 15}, {decade: 1940, count: 12},
  {decade: 1950, count: 87}, {decade: 1960, count: 116}, {decade: 1970, count: 86},
  {decade: 1980, count: 60}, {decade: 1990, count: 70}, {decade: 2000, count: 53},
  {decade: 2010, count: 44}, {decade: 2020, count: 23}
];

const hazardData = [
  {hazard: "Asbestos", identified_remediated: 145, identified_not_remediated: 186, not_identified: 177, unknown: 86},
  {hazard: "Mold", identified_remediated: 97, identified_not_remediated: 5, not_identified: 116, unknown: 376},
  {hazard: "Air Quality", identified_remediated: 114, identified_not_remediated: 6, not_identified: 131, unknown: 343},
  {hazard: "Lead", identified_remediated: 50, identified_not_remediated: 12, not_identified: 90, unknown: 442}
];

const hazardStacked = hazardData.flatMap(d => [
  {hazard: d.hazard, status: "Identified & Remediated", value: d.identified_remediated, order: 1},
  {hazard: d.hazard, status: "Identified & Not Remediated", value: d.identified_not_remediated, order: 2},
  {hazard: d.hazard, status: "Not Identified", value: d.not_identified, order: 3},
  {hazard: d.hazard, status: "Unknown", value: d.unknown, order: 4}
]);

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

const sinclairData = [
  {year: 1957, event: "Sinclair Act", type: "start", era: 1, 
   detail: "Legislation enabled consolidation of small rural schools into larger, centralized facilities for efficiency and standardization."},
  {year: 1968, event: "Peak: 116 schools", type: "peak", era: 1,
   detail: "Peak construction year during the consolidation boom. 594 schools built 1957-1980 to serve growing enrollment."},
  {year: 1980, event: "First Wave Ends", type: "end", era: 1,
   detail: "Consolidation wave completes. Schools built this era now average 45-68 years old."},
  {year: 2025, event: "Crisis: 54yr avg", type: "crisis", era: 2,
   detail: "68% of schools exceed 40-year life expectancy. 186 schools have unremediated asbestos. Deferred maintenance creates crisis."},
  {year: 2035, event: "Second Wave", type: "future", era: 3,
   detail: "Projected 114 schools to close/consolidate due to infrastructure obsolescence, not enrollment decline."}
];

const sinclairEras = [
  {start: 1957, end: 1980, label: "Consolidation\n(Growth)", color: palette.color5,
   desc: "23 years of aggressive school construction driven by enrollment growth and efficiency goals."},
  {start: 1980, end: 2025, label: "Maintenance\n(Decline)", color: palette.color3,
   desc: "45 years of aging infrastructure with inadequate reinvestment. The consolidated schools now need consolidation."},
  {start: 2025, end: 2035, label: "Second Wave\n(Obsolescence)", color: palette.color4,
   desc: "10 years of forced action as physical infrastructure becomes untenable, echoing the original Sinclair Act."}
];
```

---
```js
html`<div>
${selectedSections.includes("Infrastructure Statistics") ? html`
<div class="section" style="border: 5px solid ${sectionColors["Infrastructure Statistics"]};">
  <h2 style="font-size: 2.5rem; font-weight: 700;">Key Infrastructure Statistics</h2>
  ${Plot.plot({
    marginLeft: 220,
    marginRight: 100,
    x: {label: "Years", grid: true, domain: [0, 70]},
    y: {label: null},
    marks: [
      Plot.barX(comparisonStats, {x: "benchmark", y: "metric", fill: "#cbd5e1", fillOpacity: 0.5}),
      Plot.barX(comparisonStats, {x: "value", y: "metric", fill: sectionColors["Infrastructure Statistics"], tip: true, title: d => `${d.metric}\nActual: ${d.value} years\nBenchmark: ${d.benchmark} years\nStatus: ${d.status}`}),
      Plot.text(comparisonStats, {x: d => d.value + 5, y: "metric", text: "status", dx: 15, textAnchor: "start", fill: "#1a2332", fontSize: 11, fontWeight: "bold"})
    ],
    height: 200,
    width: 800
  })}
  <p class="insight">The Sinclair Act consolidated schools for efficiency in the 1950s-60s. Now, 70 years later, those consolidated schools need consolidation themselves—driven by infrastructure obsolescence, not enrollment growth.</p>
</div>
` : ''}

${selectedSections.includes("Age Distribution") ? html`
<div class="section" style="border: 5px solid ${sectionColors["Age Distribution"]};">
  <h2 style="font-size: 2.5rem; font-weight: 700;">School Age Distribution</h2>
  <p class="summary">594 public school buildings with average age of <strong>54 years</strong></p>
  ${Plot.plot({
    marginLeft: 180,
    x: {label: "Number of Schools", grid: true},
    y: {label: null},
    color: {domain: [10, 33], range: ["#E8F4F8", sectionColors["Age Distribution"]], legend: false},
    marks: [
      Plot.barX(ageData, {x: "schools", y: "category", fill: "percent", tip: true, title: d => `${d.schools} schools (${d.percent}%)`}),
      Plot.text(ageData, {x: "schools", y: "category", text: d => `${d.schools} (${d.percent}%)`, dx: 15, textAnchor: "start"})
    ],
    height: 300,
    width: 800
  })}
  <div class="key-points">
    • 68% of schools exceed 40-year equipment life expectancy<br>
    • 251 schools (42%) are 41-80 years old<br>
    • 57 schools (10%) are over 80 years old
  </div>
</div>
` : ''}

${selectedSections.includes("Grade Range Analysis") ? html`
<div class="section" style="border: 5px solid ${sectionColors["Grade Range Analysis"]};">
  <h2 style="font-size: 2.5rem; font-weight: 700;">School Features by Grade Range</h2>
  ${Plot.plot({
    marginLeft: 70,
    marginRight: 40,
    marginBottom: 50,
    grid: true,
    x: {label: "Average Age (Years)"},
    y: {label: "Average Enrollment"},
    color: {label: "Grade Range", legend: true},
    r: {range: [5, 25]},
    marks: [
      Plot.dot(schoolFeatures, {x: "age", y: "enrollment", fill: "category", r: "schools", tip: true, title: d => `${d.category}\nSchools: ${d.schools}\nAvg Age: ${d.age} years\nAvg Enrollment: ${d.enrollment}\nTo Replace: ${d.toReplace} (${d.percentReplace}%)`}),
      Plot.text(schoolFeatures, {x: "age", y: "enrollment", text: "category", dy: -18, fontSize: 9})
    ],
    height: 400,
    width: 750
  })}
  <p class="insight">pK-8 schools have the oldest average age (57 years) and highest replacement rate (25%).</p>
</div>
` : ''}

${selectedSections.includes("Construction Timeline") ? html`
<div class="section" style="border: 5px solid ${sectionColors["Construction Timeline"]};">
  <h2 style="font-size: 2.5rem; font-weight: 700;">Construction Timeline</h2>
  <p class="summary">Peak construction: 1960s saw 116 schools built. Average construction year: <strong>1970</strong></p>
  ${Plot.plot({
    marginBottom: 50,
    x: {label: "Construction Year", 
    tickRotate: -45,
    tickFormat: d => `${d}`
    },
    y: {label: "Number of Schools", grid: true},
    marks: [
      Plot.barY(constructionData, {x: "decade", y: "count", fill: sectionColors["Construction Timeline"], tip: true}),
      Plot.ruleY([40], {stroke: "#999", strokeDasharray: "4,4"}),
      Plot.text([{x: 2020, y: 42}], {x: "x", y: "y", text: ["40-year equipment life"], fill: "#666", fontSize: 10, dy: -5})
    ],
    height: 400,
    width: 800
  })}
</div>
` : ''}

${selectedSections.includes("Environmental Hazards") ? html`
<div class="section" style="border: 5px solid ${sectionColors["Environmental Hazards"]};">
  <h2 style="font-size: 2.5rem; font-weight: 700;">Environmental Hazards</h2>
  <p class="critical">Critical: Asbestos identified but not remediated in <strong>186 schools (31%)</strong></p>
  ${Plot.plot({
    marginLeft: 100,
    x: {label: "Number of Schools", grid: true},
    y: {label: null},
    color: {
      domain: ["Identified & Remediated", "Identified & Not Remediated", "Not Identified", "Unknown"],
      range: ["#4A90E2", "#FED9A6", "#F5A623", "#D0D0D0"],
      legend: true
    },
    marks: [
      Plot.barX(hazardStacked, Plot.stackX({x: "value", y: "hazard", fill: "status", order: "order", tip: true, title: d => `${d.hazard}\n${d.status}: ${d.value} schools`}))
    ],
    height: 350,
    width: 800
  })}
</div>
` : ''}

${selectedSections.includes("County Actions") ? html`
<div class="section" style="border: 5px solid ${sectionColors["County Actions"]};">
  <h2 style="font-size: 2.5rem; font-weight: 700;">Expected Actions by County</h2>
  <p class="summary">Next 10 years: 76% maintained, 19% renovated, 19% face closure/consolidation/replacement</p>
  ${Plot.plot({
    marginLeft: 100,
    x: {label: "Number of Schools", grid: true},
    y: {label: "County", domain: countyData.map(d => d.county).reverse()},
    color: {
      domain: ["Maintain", "Renovate", "Consolidate", "Replace", "Close"],
      range: ["#B3E2CD", "#FDDAEC", "#FED9A6", "#DECBE4", "#FBB4AE"],
      legend: true
    },
    marks: [
      Plot.barX(countyStacked, Plot.stackX({x: "value", y: "county", fill: "action", order: "order", tip: true, title: d => {
        const county = countyData.find(c => c.county === d.county);
        return `${d.county} County (Total: ${county.total})\n${d.action}: ${d.value}`;
      }}))
    ],
    height: 500,
    width: 800
  })}
  <div class="key-points" style="margin-top: 1.5rem;">
    <strong>Key Findings:</strong><br>
    • Penobscot County: Largest challenge (69 schools)<br>
    • Cumberland County: 94 schools, better funding capacity<br>
    • Rural counties: Limited financial capacity
  </div>
</div>
` : ''}

${selectedSections.includes("Historical Context") ? html`
<div class="section" style="border: 5px solid ${sectionColors["Historical Context"]};">
  <h2 style="font-size: 2.5rem; font-weight: 700;">The Sinclair Act Legacy</h2>
  
  ${Plot.plot({
    width: 800,
    height: 250,
    marginTop: 60,
    marginBottom: 60,
    marginLeft: 40,
    marginRight: 40,
    x: {domain: [1950, 2040], label: "Year", tickFormat: d => d},
    y: {domain: [0, 3], label: null, axis: null},
    marks: [
      Plot.rect(sinclairEras, {x1: "start", x2: "end", y1: 0, y2: 3, fill: "color", fillOpacity: 0.15, tip: true, title: d => `${d.label}\n${d.start}-${d.end}\n\n${d.desc}`}),
      Plot.text(sinclairEras, {x: d => (d.start + d.end) / 2, y: 2.5, text: "label", fontSize: 12, fontWeight: "600"}),
      Plot.ruleY([1.5], {stroke: "#334155", strokeWidth: 3}),
      Plot.ruleX(sinclairData, {x: "year", y1: 1.3, y2: 1.7, stroke: d => d.type === "crisis" ? palette.color3 : d.type === "future" ? palette.color4 : palette.color5, strokeWidth: 3}),
      Plot.dot(sinclairData, {x: "year", y: 1.5, r: 8, fill: d => d.type === "crisis" ? palette.color3 : d.type === "future" ? palette.color4 : palette.color5, tip: true, title: d => `${d.year}: ${d.event}\n\n${d.detail}`}),
      Plot.text(sinclairData, {x: "year", y: d => d.type === "peak" || d.type === "crisis" ? 0.8 : 0.9, text: "event", fontSize: 11, fontWeight: "500", lineAnchor: "bottom"}),
      Plot.text([{x: 2018, y: 0.3}], {x: "x", y: "y", text: ["50-60 year cycle | 10 years of change ahead"], fontSize: 13, fontWeight: "600", fill: sectionColors["Historical Context"], fontStyle: "italic"})
    ]
  })}
  
  <div style="margin-top: 2rem; padding: 1.5rem; background: var(--theme-background-alt); border-radius: 8px; border-left: 4px solid ${palette.color5};">
    <p style="margin: 0 0 1rem; font-size: 1rem; line-height: 1.7; color: var(--theme-foreground);">
      The Sinclair Act of 1957 consolidated Maine's schools for efficiency during a period of enrollment growth. Those buildings, now averaging 54 years old, face a second consolidation wave—not from growth, but from obsolescence. The infrastructure crisis is forcing the same solution the original act provided, creating a 50-60 year cycle.
    </p>
    <p style="margin: 0; font-size: 0.95rem; line-height: 1.7; color: var(--theme-foreground-faint); font-style: italic;">
      <strong>Hover over the timeline</strong> to explore key events and eras. The next decade will see 114 schools close or consolidate as buildings reach the end of their functional life.
    </p>
  </div>
</div>
` : ''}
</div>`
```

<style>
  @import url('https://fonts.googleapis.com/css2?family=Crimson+Pro:wght@300;400;500;600;700&display=swap');

  body {
    font-family: 'Crimson Pro', Charter, 'Bitstream Charter', 'Sitka Text', Cambria, serif;
    color: var(--theme-foreground);
    max-width: 1400px;
    margin: 0 auto;
    padding: 2rem;
  }

  .hero-stats {
    display: flex;
    justify-content: space-around;
    gap: 2rem;
    margin: 2rem 0;
    padding: 1.5rem 0;
  }

  .stat {
    text-align: center;
    padding: 2rem 1.5rem;
    border-radius: 16px;
    flex: 1;
    box-shadow: 0 4px 12px rgba(0,0,0,0.12);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
  }

  .stat:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 24px rgba(0,0,0,0.18);
  }

  .stat-number {
    font-size: 3.5rem;
    font-weight: 700;
    line-height: 1;
    margin-bottom: 0.75rem;
  }

  .stat-label {
    font-size: 0.95rem;
    font-weight: 500;
    color: #1a2332;
    opacity: 0.85;
  }

  /* Checkbox styling */
  input[type="checkbox"] {
    appearance: none;
    width: 18px;
    height: 18px;
    border: 2px solid #D32F2F;
    border-radius: 3px;
    background-color: #E3F2FD;
    cursor: pointer;
    position: relative;
    margin-right: 8px;
  }

  input[type="checkbox"]:checked {
    background-color: #D32F2F;
    border-color: #D32F2F;
  }

  input[type="checkbox"]:checked::after {
    content: "✓";
    position: absolute;
    color: white;
    font-size: 14px;
    font-weight: bold;
    top: -2px;
    left: 2px;
  }

  label {
    font-weight: 700;
    color: var(--theme-foreground);
    cursor: pointer;
  }

  label:has(input[type="checkbox"]) {
    display: inline-flex;
    align-items: center;
    margin-right: 1.5rem;
    margin-bottom: 0.5rem;
  }

  .section {
    background: var(--theme-background);
    padding: 2.5rem;
    border-radius: 12px;
    margin-bottom: 2.5rem;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
  }

  .summary {
    font-size: 1rem;
    color: var(--theme-foreground);
    margin-bottom: 1.5rem;
  }

  .critical {
    font-size: 1rem;
    color: var(--theme-foreground);
    font-weight: 500;
    margin-bottom: 1.5rem;
  }

  .insight {
    font-size: 0.95rem;
    color: var(--theme-foreground-faint);
    line-height: 1.6;
    margin-top: 1.5rem;
    font-style: italic;
  }

  .key-points {
    font-size: 0.95rem;
    color: var(--theme-foreground);
    line-height: 1.8;
    margin-top: 1.5rem;
  }
</style>