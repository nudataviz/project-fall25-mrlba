---
title: High-Risk Schools Report
---

<style>
  /* Color scheme matching Background Info page */
  body {
    font-family: 'Crimson Pro', Charter, 'Bitstream Charter', 'Sitka Text', Cambria, serif;
    color: #1a2332;
  }

  /* Make all headings dark color */
  h1, h2, h3, h4, h5, h6 {
    color: #1a2332;
    font-weight: 700;
  }

  h1 {
    font-size: 2.5rem;
    margin-bottom: 0.5rem;
  }

  h2 {
    font-size: 1.5rem;
  }

  /* Subtitle styling */
  h2 + p {
    font-style: italic;
    color: #4b5563;
    font-size: 1.1rem;
    margin-top: 0;
  }

  /* Make all bold text dark */
  strong, b {
    color: #1a2332;
    font-weight: 600;
  }

  .card {
  background: #E3F2FD;
  border: none;
  border-radius: 12px;
  padding: 2rem;
  text-align: center;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.card h2.big {
  font-size: 3.5rem;
  margin: 0;
  font-weight: 700;
}

/* Specific color for each card type */
.card h2.big {
  color: #1976D2; /* Dark blue for "High-Risk Schools" */
}

.card h2.critical { 
  color: #D32F2F; /* Red for CRITICAL */
}

.card h2.high { 
  color: #F57C00; /* Orange for HIGH */
}

.card h2.average { 
  color: #1a2332; /* Black for Average Risk Score */
}

.card p {
  margin: 0.5rem 0 0 0;
  color: #1a2332;
  font-size: 0.95rem;
  font-weight: 500;
  text-align: center;
}
  
  .filter-summary {
    background: #E3F2FD;
    border-left: 4px solid #1976D2;
    padding: 1rem 1.5rem;
    margin: 1rem 0;
    font-weight: 600;
    color: #1a2332;
  }
  
  .strategy-box {
    background: white;
    border: 2px solid #E3F2FD;
    border-radius: 12px;
    padding: 1.5rem;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  }
  
  .strategy-box h3 {
    color: #1a2332;
    margin: 1rem 0 0.5rem 0;
    font-size: 1.3rem;
    font-weight: 700;
  }
  
  .strategy-box h3:first-child { margin-top: 0; }
  
  .strategy-box p {
    color: #4b5563;
  }
  
  .tier-section {
    background: #E3F2FD;
    border-left: 4px solid #1976D2;
    border-radius: 6px;
    padding: 1rem;
    margin: 0.8rem 0;
    color: #1a2332;
    line-height: 1.7;
  }
  
  .tier-section strong {
    color: #1a2332;
  }
  
  .methodology-box {
    background: white;
    border: 2px solid #E3F2FD;
    border-radius: 12px;
    padding: 1.5rem;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  }
  
  .methodology-box h3 {
    color: #1a2332;
    margin-top: 0;
    font-size: 1.4rem;
    font-weight: 700;
  }
  
  .methodology-box p {
    color: #4b5563;
  }
  
  .scoring-category {
    background: #E3F2FD;
    border-left: 4px solid #1976D2;
    border-radius: 6px;
    padding: 1rem;
    margin: 1rem 0;
  }
  
  .scoring-category h4 {
    color: #1a2332;
    margin: 0 0 0.5rem 0;
    font-size: 1.1rem;
    font-weight: 600;
  }
  
  .scoring-category p {
    color: #1a2332;
  }
  
  .threshold-table {
    width: 100%;
    margin: 1rem 0;
    border-collapse: collapse;
    background: white;
  }
  
  .threshold-table td {
    padding: 0.7rem;
    border: 1px solid #cbd5e1;
    color: #1a2332;
  }
  
  .threshold-table td.critical {
    background: #ffebee;
    font-weight: bold;
    color: #D32F2F;
  }
  
  .threshold-table td.high {
    background: #fff3e0;
    font-weight: bold;
    color: #F57C00;
  }
  
  details {
    border: 2px solid #E3F2FD;
    border-radius: 12px;
    padding: 1rem;
    margin: 1rem 0;
    background: #E3F2FD;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  }
  
  details summary {
    cursor: pointer;
    font-weight: 600;
    color: #1a2332;
    padding: 0.5rem;
  }
  
  details summary:hover { 
    color: #1976D2;
  }
  
  details[open] summary {
    border-bottom: 2px solid #1976D2;
    margin-bottom: 1rem;
    padding-bottom: 1rem;
  }
  
  details[open] {
    background: #E3F2FD;
  }
  
  details > div {
    background: white;
    border-radius: 6px;
    padding: 1rem;
    margin-top: 0.5rem;
  }
  
  .collapse-hint {
    font-size: 0.75rem;
    font-weight: 400;
    color: #6b7280;
    opacity: 0.7;
  }
</style>

# Maine School Closure Risk Assessment

*High-Risk Acquisition Targets for MRLBA*

Analysis identifying schools at highest risk of closure: **CRITICAL** (1-3 year timeline) and **HIGH** (3-5 year timeline).
```js
import * as Plot from "npm:@observablehq/plot";
import * as d3 from "npm:d3";
```
```js
// Load raw data files
const demographics = await FileAttachment("data/demographics.csv").csv({typed: true});
const childPop = await FileAttachment("data/tract_child_population.csv").csv({typed: true});
const epasSites = await FileAttachment("data/epa_sites.csv").csv({typed: true});
const schoolEnrollment = await FileAttachment("data/school_enrollment_timeseries.csv").csv({typed: true});
```
```js
// Calculate distance between two coordinates (Haversine formula)
function calculateDistance(lat1, lon1, lat2, lon2) {
  const R = 3959;
  const dLat = (lat2 - lat1) * Math.PI / 180;
  const dLon = (lon2 - lon1) * Math.PI / 180;
  const a = Math.sin(dLat/2) * Math.sin(dLat/2) +
            Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) *
            Math.sin(dLon/2) * Math.sin(dLon/2);
  const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
  return R * c;
}

function countNearbySchools(school, allSchools, radiusMiles = 10) {
  if (!school.lat || !school.lon) return 0;
  return allSchools.filter(s => {
    if (!s.lat || !s.lon || s.ncessch === school.ncessch) return false;
    const distance = calculateDistance(school.lat, school.lon, s.lat, s.lon);
    return distance <= radiusMiles;
  }).length;
}
```
```js
// Risk scoring function
function calculateSchoolRiskScore(school, childPop, nearbySchoolCount) {
  let score = 0;
  let factors = [];
  
  const enrollment = school.enrollment || 0;
  const level = school.level;
  let enrollmentSizePoints = 0;
  
  if (level === 'Elementary') {
    if (enrollment < 50) {
      enrollmentSizePoints = 20;
      factors.push(`Very small elementary (${enrollment})`);
    } else if (enrollment < 75) {
      enrollmentSizePoints = 15;
      factors.push(`Small elementary (${enrollment})`);
    } else if (enrollment < 100) enrollmentSizePoints = 10;
    else if (enrollment < 150) enrollmentSizePoints = 5;
  } else if (level === 'Middle') {
    if (enrollment < 75) {
      enrollmentSizePoints = 20;
      factors.push(`Very small middle (${enrollment})`);
    } else if (enrollment < 100) {
      enrollmentSizePoints = 15;
      factors.push(`Small middle (${enrollment})`);
    } else if (enrollment < 150) enrollmentSizePoints = 10;
    else if (enrollment < 225) enrollmentSizePoints = 5;
  } else if (level === 'High') {
    if (enrollment < 100) {
      enrollmentSizePoints = 20;
      factors.push(`Very small high school (${enrollment})`);
    } else if (enrollment < 150) {
      enrollmentSizePoints = 15;
      factors.push(`Small high school (${enrollment})`);
    } else if (enrollment < 200) enrollmentSizePoints = 10;
    else if (enrollment < 300) enrollmentSizePoints = 5;
  }
  
  score += enrollmentSizePoints;
  
  const str = school.student_teacher_ratio;
  let strPoints = 0;
  if (str && str > 0) {
    if (str < 8) {
      strPoints = 15;
      factors.push(`Very low STR (${str.toFixed(1)}:1)`);
    } else if (str < 10) {
      strPoints = 12;
      factors.push(`Low STR (${str.toFixed(1)}:1)`);
    } else if (str < 12) strPoints = 8;
    else if (str < 14) strPoints = 4;
  }
  score += strPoints;
  
  const tractChildPop = childPop
    .filter(d => d.geoid === school.geoid)
    .sort((a, b) => a.year - b.year);
  
  let childPopTrendPoints = 0;
  if (tractChildPop.length >= 2) {
    const firstPop = tractChildPop[0].pop_under_5;
    const lastPop = tractChildPop[tractChildPop.length - 1].pop_under_5;
    const childPopTrend = ((lastPop - firstPop) / firstPop) * 100;
    
    if (childPopTrend < -30) {
      childPopTrendPoints = 12;
      factors.push(`Sharp child pop decline (${childPopTrend.toFixed(1)}%)`);
    } else if (childPopTrend < -20) {
      childPopTrendPoints = 10;
      factors.push(`Strong child pop decline (${childPopTrend.toFixed(1)}%)`);
    } else if (childPopTrend < -10) {
      childPopTrendPoints = 7;
      factors.push(`Child pop decline (${childPopTrend.toFixed(1)}%)`);
    } else if (childPopTrend < -5) childPopTrendPoints = 4;
    else if (childPopTrend < 0) childPopTrendPoints = 2;
  }
  score += childPopTrendPoints;
  
  const latestChildPop = tractChildPop.length > 0 ? tractChildPop[tractChildPop.length - 1].pop_under_5 : null;
  let childPopPoints = 0;
  if (latestChildPop !== null) {
    if (latestChildPop < 50) {
      childPopPoints = 10;
      factors.push(`Very low child pop (${latestChildPop})`);
    } else if (latestChildPop < 100) {
      childPopPoints = 8;
      factors.push(`Low child pop (${latestChildPop})`);
    } else if (latestChildPop < 200) childPopPoints = 5;
    else if (latestChildPop < 300) childPopPoints = 2;
  }
  score += childPopPoints;
  
  const medianAge = school.median_age;
  let agePoints = 0;
  if (medianAge) {
    if (medianAge > 52) {
      agePoints = 8;
      factors.push(`Aging population (${medianAge.toFixed(1)} yrs)`);
    } else if (medianAge > 48) {
      agePoints = 6;
      factors.push(`Older population (${medianAge.toFixed(1)} yrs)`);
    } else if (medianAge > 45) agePoints = 4;
    else if (medianAge > 42) agePoints = 2;
  }
  score += agePoints;
  
  const povertyRate = school.poverty_rate;
  let povertyPoints = 0;
  if (povertyRate !== null && povertyRate !== undefined) {
    if (povertyRate > 30) {
      povertyPoints = 8;
      factors.push(`Very high poverty (${povertyRate.toFixed(1)}%)`);
    } else if (povertyRate > 25) {
      povertyPoints = 7;
      factors.push(`High poverty (${povertyRate.toFixed(1)}%)`);
    } else if (povertyRate > 20) povertyPoints = 6;
    else if (povertyRate > 15) povertyPoints = 4;
    else if (povertyRate > 10) povertyPoints = 2;
  }
  score += povertyPoints;
  
  const income = school.income;
  let incomePoints = 0;
  if (income && income > 0) {
    if (income < 40000) {
      incomePoints = 7;
      factors.push(`Low income ($${(income/1000).toFixed(0)}k)`);
    } else if (income < 45000) incomePoints = 6;
    else if (income < 50000) incomePoints = 5;
    else if (income < 60000) incomePoints = 3;
    else if (income < 70000) incomePoints = 1;
  }
  score += incomePoints;
  
  const unemployment = school.unemployment;
  let unemploymentPoints = 0;
  if (unemployment !== null && unemployment !== undefined) {
    if (unemployment > 10) {
      unemploymentPoints = 5;
      factors.push(`High unemployment (${unemployment.toFixed(1)}%)`);
    } else if (unemployment > 8) unemploymentPoints = 4;
    else if (unemployment > 6) unemploymentPoints = 3;
    else if (unemployment > 4) unemploymentPoints = 2;
  }
  score += unemploymentPoints;
  
  const locale = String(school.locale || '');
  let localePoints = 0;
  if (locale === '43') {
    localePoints = 10;
    factors.push('Rural remote');
  } else if (locale === '42') {
    localePoints = 8;
    factors.push('Rural distant');
  } else if (locale === '41') {
    localePoints = 7;
    factors.push('Rural fringe');
  } else if (locale === '33') {
    localePoints = 6;
    factors.push('Town remote');
  } else if (locale === '32') localePoints = 5;
  else if (locale === '31') localePoints = 4;
  else if (locale.startsWith('2')) localePoints = locale === '23' ? 1 : 2;
  score += localePoints;
  
  let densityPoints = 0;
  if (nearbySchoolCount >= 5) {
    densityPoints = 5;
    factors.push(`High consolidation risk (${nearbySchoolCount} nearby)`);
  } else if (nearbySchoolCount >= 3) densityPoints = 4;
  else if (nearbySchoolCount >= 2) densityPoints = 2;
  else if (nearbySchoolCount >= 1) densityPoints = 1;
  score += densityPoints;
  
  const extremeVulnerability = enrollmentSizePoints >= 15 && localePoints >= 7 && childPopTrendPoints >= 7;
  if (extremeVulnerability) {
    score *= 1.15;
    factors.push('Extreme vulnerability');
  }
  
  const highRiskCategories = [
    enrollmentSizePoints >= 15,
    childPopTrendPoints >= 7,
    povertyPoints >= 6,
    localePoints >= 7,
    strPoints >= 12
  ].filter(Boolean).length;
  
  if (highRiskCategories >= 4) {
    score += 10;
    factors.push('Multiple critical factors');
  }
  
  score = Math.min(score, 100);
  
  let category;
  if (score >= 65) category = 'CRITICAL';
  else if (score >= 45) category = 'HIGH';
  else if (score >= 25) category = 'MODERATE';
  else category = 'LOW';
  
  return {
    score: Math.round(score * 10) / 10,
    category,
    factors
  };
}
```
```js
// Calculate risk scores
const schoolRiskScores = demographics
  .filter(d => d.ncessch && d.lat && d.lon && !isNaN(parseFloat(d.lat)) && !isNaN(parseFloat(d.lon)))
  .map(school => {
    const processedSchool = {...school, lat: parseFloat(school.lat), lon: parseFloat(school.lon)};
    const nearbyCount = countNearbySchools(processedSchool, demographics);
    const riskData = calculateSchoolRiskScore(processedSchool, childPop, nearbyCount);
    
    return {
      school_name: school.address?.split('-')[0]?.trim() || 'Unknown',
      county: school.county_name,
      level: school.level,
      enrollment: school.enrollment,
      locale: String(school.locale || ''),
      poverty_rate: school.poverty_rate,
      median_age: school.median_age,
      nearby_count: nearbyCount,
      ...riskData
    };
  })
  .sort((a, b) => b.score - a.score);

const highRiskSchools = schoolRiskScores.filter(s => s.category === 'CRITICAL' || s.category === 'HIGH');
```

<div class="grid grid-cols-4" style="margin: 1.5rem 0;">
  <div class="card">
    <h2 class="big">${highRiskSchools.length}</h2>
    <p>High-Risk Schools</p>
  </div>
  <div class="card">
    <h2 class="big critical">${schoolRiskScores.filter(s => s.category === 'CRITICAL').length}</h2>
    <p>CRITICAL (65-100)</p>
  </div>
  <div class="card">
    <h2 class="big high">${schoolRiskScores.filter(s => s.category === 'HIGH').length}</h2>
    <p>HIGH (45-64)</p>
  </div>
  <div class="card">
    <h2 class="big average">${d3.mean(highRiskSchools, s => s.score).toFixed(1)}</h2>
    <p>Average Risk Score</p>
  </div>
</div>

---

<details>
<summary><h2 style="display: inline; cursor: pointer;">High-Risk Schools Ranked by Score <span class="collapse-hint">(Click to Expand)</span></h2></summary>

<div style="margin-top: 1rem;">
<p>Names, locations, scores, and risk factors for all ${highRiskSchools.length} CRITICAL and HIGH risk schools.</p>

```js
const categoryFilter = view(Inputs.select(
  ["All", "CRITICAL", "HIGH"],
  {label: "Filter by Category:", value: "All"}
));

const countyFilter = view(Inputs.select(
  ["All Counties", ...new Set(highRiskSchools.map(s => s.county).sort())],
  {label: "Filter by County:", value: "All Counties"}
));
```
```js
const filtered = highRiskSchools.filter(s => {
  const categoryMatch = categoryFilter === "All" || s.category === categoryFilter;
  const countyMatch = countyFilter === "All Counties" || s.county === countyFilter;
  return categoryMatch && countyMatch;
});
```

<div class="filter-summary">Showing ${filtered.length} of ${highRiskSchools.length} schools</div>

```js
const tableData = filtered.map((s, i) => ({
  "Rank": highRiskSchools.indexOf(s) + 1,
  "School Name": s.school_name,
  "Score": s.score,
  "Risk": s.category,
  "County": s.county,
  "Level": s.level,
  "Enrollment": s.enrollment,
  "Location": s.locale === '43' ? 'Rural Remote' : 
              s.locale === '42' ? 'Rural Distant' :
              s.locale === '41' ? 'Rural Fringe' : 
              s.locale === '33' ? 'Town Remote' : `Code ${s.locale}`,
  "Why High-Risk": s.factors.join(" | ")
}));

display(Inputs.table(tableData, {
  rows: 50,
  width: {
    "Rank": 50,
    "School Name": 220,
    "Score": 60,
    "Risk": 90,
    "County": 130,
    "Level": 75,
    "Enrollment": 85,
    "Location": 115,
    "Why High-Risk": 450
  }
}));
```
</div>

</details>

---

<details>
<summary><h2 style="display: inline; cursor: pointer;">Analysis Charts <span class="collapse-hint">(Click to Expand)</span></h2></summary>

<div style="margin-top: 1.5rem;">

```js
const factorCounts = new Map();
highRiskSchools.forEach(school => {
  school.factors.forEach(factor => {
    let normalized = factor.replace(/\(.*?\)/g, '').trim();
    factorCounts.set(normalized, (factorCounts.get(normalized) || 0) + 1);
  });
});
const factorData = Array.from(factorCounts.entries())
  .map(([factor, count]) => ({factor, count}))
  .sort((a, b) => b.count - a.count)
  .slice(0, 10);
```
```js
const countyGroups = d3.rollup(
  highRiskSchools,
  v => ({count: v.length, avgScore: d3.mean(v, d => d.score)}),
  d => d.county
);
const countyData = Array.from(countyGroups.entries())
  .map(([county, stats]) => ({county, ...stats, avgScore: Math.round(stats.avgScore * 10) / 10}))
  .sort((a, b) => b.count - a.count)
  .slice(0, 12);
```

### Risk Score Distribution

${resize((width) => Plot.plot({
  width,
  height: 350,
  marginLeft: 60,
  marginBottom: 50,
  x: {
    label: "Risk Score",
    domain: [40, 75]
  },
  y: {
    label: "Number of Schools",
    grid: true
  },
  color: {
    domain: ["HIGH", "CRITICAL"],
    range: ["#F57C00", "#D32F2F"],
    legend: true
  },
  marks: [
    Plot.rectY(highRiskSchools, Plot.binX({y: "count", fill: "category"}, {x: "score", thresholds: 15, fill: "category"})),
    Plot.ruleY([0]),
    Plot.ruleX([65], {stroke: "#D32F2F", strokeWidth: 2, strokeDasharray: "4 4"})
  ]
}))}

---

### Enrollment vs Risk Score

${resize((width) => Plot.plot({
  width,
  height: 450,
  marginLeft: 70,
  marginBottom: 60,
  marginRight: 40,
  x: {
    label: "Student Enrollment",
    type: "linear",
    domain: [0, 300],
    grid: true
  },
  y: {
    label: "Risk Score",
    domain: [40, 80],
    grid: true
  },
  color: {
    domain: ["HIGH", "CRITICAL"],
    range: ["#F57C00", "#D32F2F"],
    legend: true
  },
  marks: [
    Plot.dot(highRiskSchools, {
      x: "enrollment",
      y: "score",
      fill: "category",
      r: 5,
      fillOpacity: 0.6,
      stroke: d => d.category === "CRITICAL" ? "#B71C1C" : "#E65100",
      strokeWidth: 1.5,
      title: d => `${d.school_name}\n${d.county}\nEnrollment: ${d.enrollment}\nRisk Score: ${d.score}`,
      tip: true
    }),
    Plot.ruleY([65], {
      stroke: "#D32F2F",
      strokeWidth: 3,
      strokeDasharray: "8 4"
    }),
    Plot.text([[250, 66]], {
      x: d => d[0],
      y: d => d[1],
      text: ["CRITICAL threshold (65)"],
      fill: "#D32F2F",
      fontSize: 12,
      fontWeight: "bold",
      textAnchor: "end"
    })
  ]
}))}

---

### Most Common Risk Factors

${resize((width) => Plot.plot({
  width,
  height: 350,
  marginLeft: 220,
  marginBottom: 50,
  x: {
    label: "Number of Schools",
    grid: true
  },
  y: {
    label: null
  },
  marks: [
    Plot.barX(factorData, {
      x: "count",
      y: "factor",
      fill: "#1976D2",
      sort: {y: "-x"},
      tip: true
    }),
    Plot.text(factorData, {
      x: "count",
      y: "factor",
      text: d => d.count,
      dx: 15,
      textAnchor: "start",
      fill: "#1565C0",
      fontSize: 11,
      fontWeight: "bold"
    })
  ]
}))}

---

### High-Risk Schools by County

${resize((width) => Plot.plot({
  width,
  height: 350,
  marginLeft: 150,
  marginBottom: 50,
  x: {
    label: "Number of Schools",
    grid: true
  },
  y: {
    label: null
  },
  color: {
    type: "linear",
    scheme: "reds",
    legend: true,
    label: "Average Risk Score"
  },
  marks: [
    Plot.barX(countyData, {
      x: "count",
      y: "county",
      fill: "avgScore",
      sort: {y: "-x"},
      tip: true
    }),
    Plot.text(countyData, {
      x: "count",
      y: "county",
      text: d => d.count,
      dx: 15,
      fill: "#1565C0",
      fontSize: 11,
      fontWeight: "bold"
    })
  ]
}))}

</div>

</details>

---

<details>
<summary><h2 style="display: inline; cursor: pointer;">Acquisition Strategy <span class="collapse-hint">(Click to Expand)</span></h2></summary>

<div class="strategy-box" style="margin-top: 1.5rem;">
  <h3>Tier 1: CRITICAL Risk (65-100)</h3>
  <p><strong>${schoolRiskScores.filter(s => s.category === 'CRITICAL').length} schools</strong> - Closure risk in 1-3 years</p>
  <div class="tier-section">
    <strong>Actions:</strong> Begin due diligence immediately, focus on rural locations, assess land value, establish district relationships
    <div style="margin-top: 0.8rem;"><strong>Profile:</strong> Elementary less than 50 students, Middle less than 75, High less than 100, very low student-teacher ratios, remote rural, multiple risk factors</div>
  </div>

  <h3>Tier 2: HIGH Risk (45-64)</h3>
  <p><strong>${schoolRiskScores.filter(s => s.category === 'HIGH').length} schools</strong> - Closure risk in 3-5 years</p>
  <div class="tier-section">
    <strong>Actions:</strong> Build relationships, monitor for acceleration, identify regional clusters
    <div style="margin-top: 0.8rem;"><strong>Timing:</strong> More flexible window, position for future opportunity</div>
  </div>

  <h3>Screening Criteria</h3>
  <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1.5rem;">
    <div>
      <strong>Must-Have:</strong>
      <ol style="color: #1a2332; margin: 0.5rem 0; line-height: 1.7;">
        <li>Risk score 65+ or 45+</li>
        <li>Rural location</li>
        <li>Low enrollment</li>
        <li>Geographic access</li>
      </ol>
    </div>
    <div>
      <strong>High-Value:</strong>
      <ol style="color: #1a2332; margin: 0.5rem 0; line-height: 1.7;">
        <li>Multiple critical factors</li>
        <li>Declining child population</li>
        <li>Extreme vulnerability flag</li>
        <li>Consolidation pressure</li>
      </ol>
    </div>
  </div>
</div>

</details>

---

<details>
<summary><h2 style="display: inline; cursor: pointer;">Methodology <span class="collapse-hint">(Click to Expand)</span></h2></summary>

<div class="methodology-box" style="margin-top: 1.5rem;">
  <h3>Risk Scoring (0-100 Points)</h3>
  
  <div class="scoring-category">
    <h4>Enrollment and Viability (35 pts)</h4>
    <p>Enrollment size (20 pts), Student-teacher ratio (15 pts)</p>
  </div>
  
  <div class="scoring-category">
    <h4>Demographics and Pipeline (30 pts)</h4>
    <p>Child population trend (12 pts), Current child population (10 pts), Median age (8 pts)</p>
  </div>
  
  <div class="scoring-category">
    <h4>Economic Distress (20 pts)</h4>
    <p>Poverty rate (8 pts), Median income (7 pts), Unemployment (5 pts)</p>
  </div>
  
  <div class="scoring-category">
    <h4>Geographic Risk (15 pts)</h4>
    <p>Rural location (10 pts), School density (5 pts)</p>
  </div>

  <p><strong>Adjustments:</strong> Extreme vulnerability multiplier (x1.15), Multiple critical factors (+10)</p>

  <table class="threshold-table">
    <tr>
      <td><strong>65-100</strong></td>
      <td class="critical">CRITICAL</td>
      <td>1-3 years</td>
    </tr>
    <tr>
      <td><strong>45-64</strong></td>
      <td class="high">HIGH</td>
      <td>3-5 years</td>
    </tr>
  </table>
</div>

</details>