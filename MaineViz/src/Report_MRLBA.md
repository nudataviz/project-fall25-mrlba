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
  border-radius: 6px;
  padding: 0.5rem 0.75rem;
  text-align: center;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.card h2.big {
  font-size: 1.5rem;
  margin: 0;
  font-weight: 700;
  line-height: 1;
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
  margin: 0.15rem 0 0 0;
  color: #1a2332;
  font-size: 0.65rem;
  font-weight: 500;
  text-align: center;
  line-height: 1.1;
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
  
  details {
    border: 2px solid #D32F2F;
    border-radius: 12px;
    padding: 1rem;
    margin: 1rem 0;
    background: #E3F2FD;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  }
  
  details summary {
    cursor: pointer;
    font-weight: 600;
    color: #D32F2F;
    padding: 0.5rem;
  }
  
  details summary:hover { 
    color: #B71C1C;
  }
  
  details[open] summary {
    border-bottom: 2px solid #D32F2F;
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

Maine's schools are closing at an alarming rate due to three converging factors: 
- **Aging Infrastructure: 68% of buildings exceed 40-year life expectancy**
- **Declining Enrollment: 73% of districts lost students 2019-2024, totaling 10,000 fewer students statewide**
- **Shrinking Child Populations: Children under 5 dropped 5% from 2013-2023** 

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
// Risk algorithm weights (matching Interactive Map defaults)
const weights = {
  enrollmentDecline: 10,
  childPopDecline: 10,
  poverty: 0,
  education: 0,
  unemployment: 0
};

// Maximum possible score for normalization
const maxPossibleScore = weights.enrollmentDecline + weights.childPopDecline + 
                         weights.poverty + weights.education + weights.unemployment;
```
```js
// Risk scoring function - matches Interactive Map methodology
function calculateSchoolRiskScore(school, childPop, enrollmentHistory, weights) {
  let riskScore = 0;
  let riskFactors = [];
  
  // 1. Enrollment decline (if data available)
  const enrollmentData = school.ncessch ? 
    enrollmentHistory.filter(d => d.ncessch === school.ncessch).sort((a, b) => a.year - b.year) : [];
  
  if (enrollmentData.length > 1) {
    const enrollTrend = ((enrollmentData[enrollmentData.length - 1].enrollment - enrollmentData[0].enrollment) / enrollmentData[0].enrollment * 100);
    if (enrollTrend < -10) {
      riskScore += weights.enrollmentDecline;
      riskFactors.push(`Enrollment declining (${enrollTrend.toFixed(1)}%)`);
    }
  }
  
  // 2. Child population decline (if data available)
  const tractData = school.geoid ? 
    childPop.filter(d => d.geoid === school.geoid).sort((a, b) => a.year - b.year) : [];
  
  if (tractData.length > 0) {
    const childPopTrend = ((tractData[tractData.length - 1].pop_under_5 - tractData[0].pop_under_5) / tractData[0].pop_under_5 * 100);
    if (childPopTrend < -5) {
      riskScore += weights.childPopDecline;
      riskFactors.push(`Child population declining (${childPopTrend.toFixed(1)}%)`);
    }
  }
  
  // 3. Poverty rate (higher is riskier)
  if (school.poverty_rate && school.poverty_rate > 15) {
    const povertyFactor = Math.min((school.poverty_rate - 15) / 20, 1); // Normalize 15-35% to 0-1
    riskScore += weights.poverty * povertyFactor;
    riskFactors.push(`High poverty (${school.poverty_rate.toFixed(1)}%)`);
  }
  
  // 4. Education level (lower bachelor's degree attainment is riskier)
  if (school.bachelors && school.bachelors < 20) {
    const educationFactor = Math.min((20 - school.bachelors) / 15, 1); // Normalize 5-20% to 0-1
    riskScore += weights.education * educationFactor;
    riskFactors.push(`Low education (${school.bachelors.toFixed(1)}% bachelor's)`);
  }
  
  // 5. Unemployment rate (higher is riskier)
  if (school.unemployment && school.unemployment > 5) {
    const unemploymentFactor = Math.min((school.unemployment - 5) / 10, 1); // Normalize 5-15% to 0-1
    riskScore += weights.unemployment * unemploymentFactor;
    riskFactors.push(`High unemployment (${school.unemployment.toFixed(1)}%)`);
  }
  
  // Normalize to 0-10 scale
  const normalizedRisk = maxPossibleScore > 0 ? (riskScore / maxPossibleScore) * 10 : 0;
  
  // Define categories based on 0-10 scale
  let category;
  if (normalizedRisk >= 6.5) category = 'CRITICAL';
  else if (normalizedRisk >= 4.5) category = 'HIGH';
  else if (normalizedRisk >= 2.5) category = 'MODERATE';
  else category = 'LOW';
  
  return {
    score: Math.min(normalizedRisk, 10) || 0,
    category,
    factors: riskFactors
  };
}
```
```js
// Calculate risk scores
const schoolRiskScores = demographics
  .filter(d => d.ncessch && d.lat && d.lon && !isNaN(parseFloat(d.lat)) && !isNaN(parseFloat(d.lon)))
  .map(school => {
    const processedSchool = {...school, lat: parseFloat(school.lat), lon: parseFloat(school.lon)};
    const riskData = calculateSchoolRiskScore(processedSchool, childPop, schoolEnrollment, weights);
    
    return {
      school_name: school.address?.split('-')[0]?.trim() || 'Unknown',
      county: school.county_name,
      level: school.level,
      enrollment: school.enrollment,
      locale: String(school.locale || ''),
      poverty_rate: school.poverty_rate,
      median_age: school.median_age,
      ...riskData
    };
  })
  .sort((a, b) => b.score - a.score);

const highRiskSchools = schoolRiskScores.filter(s => s.category === 'CRITICAL' || s.category === 'HIGH');
```

<div class="grid grid-cols-4" style="margin: 0.5rem 0; gap: 0.5rem;">
  <div class="card">
    <h2 class="big">${highRiskSchools.length}</h2>
    <p>High-Risk Schools</p>
  </div>
  <div class="card">
    <h2 class="big critical">${schoolRiskScores.filter(s => s.category === 'CRITICAL').length}</h2>
    <p>CRITICAL (6.5-10)</p>
  </div>
  <div class="card">
    <h2 class="big high">${schoolRiskScores.filter(s => s.category === 'HIGH').length}</h2>
    <p>HIGH (4.5-6.4)</p>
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
  "Score": s.score.toFixed(1),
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
    domain: [0, 10]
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
    Plot.ruleX([6.5], {stroke: "#D32F2F", strokeWidth: 2, strokeDasharray: "4 4"}),
    Plot.text([[9, 50]], {
      x: d => d[0],
      y: d => d[1],
      text: ["CRITICAL threshold (6.5)"],
      fill: "#D32F2F",
      fontSize: 11,
      fontWeight: "bold",
      textAnchor: "end"
    })
  ]
}))}

---

### Enrollment Distribution by Risk Category

```js
const enrollmentViewType = view(Inputs.select(
  ["By Risk Category", "Total Count"],
  {label: "View:", value: "By Risk Category"}
));
```

```js
resize((width) => {
  if (enrollmentViewType === "By Risk Category") {
    return Plot.plot({
      width,
      height: 400,
      marginLeft: 80,
      marginBottom: 60,
      x: {label: "Student Enrollment", grid: true},
      y: {label: "Number of Schools", grid: true},
      color: {domain: ["HIGH", "CRITICAL"], range: ["#F57C00", "#D32F2F"], legend: true},
      marks: [
        Plot.lineY(highRiskSchools, Plot.binX({y: "count"}, {x: "enrollment", stroke: "category", thresholds: 20, strokeWidth: 2.5})),
        Plot.dot(highRiskSchools, Plot.binX({y: "count"}, {x: "enrollment", fill: "category", thresholds: 20, r: 4})),
        Plot.ruleY([0])
      ]
    });
  } else {
    return Plot.plot({
      width,
      height: 400,
      marginLeft: 80,
      marginBottom: 60,
      x: {label: "Student Enrollment", grid: true},
      y: {label: "Number of Schools", grid: true},
      marks: [
        Plot.lineY(highRiskSchools, Plot.binX({y: "count"}, {x: "enrollment", stroke: "#800020", strokeWidth: 2.5})),
        Plot.dot(highRiskSchools, Plot.binX({y: "count"}, {x: "enrollment", fill: "#800020", r: 4})),
        Plot.ruleY([0])
      ]
    });
  }
})
```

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
  <h3>Tier 1: CRITICAL Risk (6.5-10)</h3>
  <p><strong>${schoolRiskScores.filter(s => s.category === 'CRITICAL').length} schools</strong> - Closure risk in 1-3 years</p>
  <div class="tier-section">
    <strong>Actions:</strong> Begin due diligence immediately, focus on schools with declining enrollment and child population, assess land value, establish district relationships
    <div style="margin-top: 0.8rem;"><strong>Profile:</strong> Schools showing both enrollment decline (>10%) and child population decline (>5%) in their census tract</div>
  </div>

  <h3>Tier 2: HIGH Risk (4.5-6.4)</h3>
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
        <li>Risk score 6.5+ or 4.5+</li>
        <li>Enrollment declining >10%</li>
        <li>Child population declining >5%</li>
        <li>Geographic access</li>
      </ol>
    </div>
    <div>
      <strong>High-Value:</strong>
      <ol style="color: #1a2332; margin: 0.5rem 0; line-height: 1.7;">
        <li>Both enrollment and population declining</li>
        <li>Rural location</li>
        <li>Economic distress indicators</li>
        <li>Consolidation opportunities</li>
      </ol>
    </div>
  </div>
</div>

</details>