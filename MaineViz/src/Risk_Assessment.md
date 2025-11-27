---
title: School Closure Risk Assessment by Geographic Area
---

# Maine School Closure Risk Assessment
## Interactive Choropleth Analysis by County

Explore the geographic distribution of risk factors associated with school closures across Maine. Toggle between different indicators to understand which areas face the highest risk of school closures.

**Data Source:** Current snapshot analysis using 2023-2024 school demographics and census data.

---
```js
import * as Plot from "npm:@observablehq/plot";
import {feature} from "npm:topojson-client";
import * as Inputs from "npm:@observablehq/inputs";
import * as d3 from "npm:d3";
```
```js
// Load all data sources
const demographics = await FileAttachment("data/demographics.csv").csv({typed: true});
const childPop = await FileAttachment("data/tract_child_population.csv").csv({typed: true});

console.log("Data loaded successfully:");
console.log("- Demographics:", demographics.length, "schools");
console.log("- Child Population:", childPop.length, "records");
```
```js
// Load Maine geography at county level
const us = await fetch("https://cdn.jsdelivr.net/npm/us-atlas@3/counties-10m.json").then(r => r.json());
const counties = feature(us, us.objects.counties)
  .features
  .filter(d => d.id.startsWith("23"));

console.log("Counties loaded:", counties.length);
```
```js
// Calculate distance between two coordinates (Haversine formula)
function calculateDistance(lat1, lon1, lat2, lon2) {
  const R = 3959; // Earth's radius in miles
  const dLat = (lat2 - lat1) * Math.PI / 180;
  const dLon = (lon2 - lon1) * Math.PI / 180;
  const a = Math.sin(dLat/2) * Math.sin(dLat/2) +
            Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) *
            Math.sin(dLon/2) * Math.sin(dLon/2);
  const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
  return R * c;
}

// Count nearby schools within radius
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
// REVISED SCHOOL-LEVEL RISK SCORING FUNCTION
// Based on current snapshot data only - no historical enrollment trends
function calculateSchoolRiskScore(school, childPop, nearbySchoolCount) {
  let score = 0;
  let factors = [];
  let details = {};
  
  // 1. ENROLLMENT SIZE & VIABILITY (35 points max)
  
  // Current enrollment size - most critical factor (20 points)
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
    } else if (enrollment < 100) {
      enrollmentSizePoints = 10;
    } else if (enrollment < 150) {
      enrollmentSizePoints = 5;
    }
  } else if (level === 'Middle') {
    if (enrollment < 75) {
      enrollmentSizePoints = 20;
      factors.push(`Very small middle school (${enrollment})`);
    } else if (enrollment < 100) {
      enrollmentSizePoints = 15;
      factors.push(`Small middle school (${enrollment})`);
    } else if (enrollment < 150) {
      enrollmentSizePoints = 10;
    } else if (enrollment < 225) {
      enrollmentSizePoints = 5;
    }
  } else if (level === 'High') {
    if (enrollment < 100) {
      enrollmentSizePoints = 20;
      factors.push(`Very small high school (${enrollment})`);
    } else if (enrollment < 150) {
      enrollmentSizePoints = 15;
      factors.push(`Small high school (${enrollment})`);
    } else if (enrollment < 200) {
      enrollmentSizePoints = 10;
    } else if (enrollment < 300) {
      enrollmentSizePoints = 5;
    }
  } else {
    // Default for other types
    if (enrollment < 50) enrollmentSizePoints = 20;
    else if (enrollment < 75) enrollmentSizePoints = 15;
    else if (enrollment < 100) enrollmentSizePoints = 10;
    else if (enrollment < 150) enrollmentSizePoints = 5;
  }
  
  score += enrollmentSizePoints;
  details.enrollmentSize = {points: enrollmentSizePoints, value: enrollment};
  
  // Student-teacher ratio efficiency (15 points)
  const str = school.student_teacher_ratio;
  let strPoints = 0;
  
  if (str !== null && str !== undefined && str > 0) {
    if (str < 8) {
      strPoints = 15;
      factors.push(`Very low student-teacher ratio (${str.toFixed(1)}:1)`);
    } else if (str < 10) {
      strPoints = 12;
      factors.push(`Low student-teacher ratio (${str.toFixed(1)}:1)`);
    } else if (str < 12) {
      strPoints = 8;
    } else if (str < 14) {
      strPoints = 4;
    }
  }
  
  score += strPoints;
  details.studentTeacherRatio = {points: strPoints, value: str};
  
  // 2. DEMOGRAPHICS & FUTURE PIPELINE (30 points max)
  
  // Child population trend in tract (12 points)
  const tractChildPop = childPop
    .filter(d => d.geoid === school.geoid)
    .sort((a, b) => a.year - b.year);
  
  let childPopTrend = null;
  let childPopTrendPoints = 0;
  
  if (tractChildPop.length >= 2) {
    const firstPop = tractChildPop[0].pop_under_5;
    const lastPop = tractChildPop[tractChildPop.length - 1].pop_under_5;
    childPopTrend = ((lastPop - firstPop) / firstPop) * 100;
    
    if (childPopTrend < -30) {
      childPopTrendPoints = 12;
      factors.push(`Sharp child pop decline (${childPopTrend.toFixed(1)}%)`);
    } else if (childPopTrend < -20) {
      childPopTrendPoints = 10;
      factors.push(`Strong child pop decline (${childPopTrend.toFixed(1)}%)`);
    } else if (childPopTrend < -10) {
      childPopTrendPoints = 7;
      factors.push(`Child pop decline (${childPopTrend.toFixed(1)}%)`);
    } else if (childPopTrend < -5) {
      childPopTrendPoints = 4;
    } else if (childPopTrend < 0) {
      childPopTrendPoints = 2;
    }
  }
  
  score += childPopTrendPoints;
  details.childPopTrend = {points: childPopTrendPoints, value: childPopTrend};
  
  // Current child population (10 points)
  const latestChildPop = tractChildPop.length > 0 
    ? tractChildPop[tractChildPop.length - 1].pop_under_5 
    : null;
  
  let childPopPoints = 0;
  if (latestChildPop !== null) {
    if (latestChildPop < 50) {
      childPopPoints = 10;
      factors.push(`Very low child population (${latestChildPop})`);
    } else if (latestChildPop < 100) {
      childPopPoints = 8;
      factors.push(`Low child population (${latestChildPop})`);
    } else if (latestChildPop < 200) {
      childPopPoints = 5;
    } else if (latestChildPop < 300) {
      childPopPoints = 2;
    }
  }
  
  score += childPopPoints;
  details.childPop = {points: childPopPoints, value: latestChildPop};
  
  // Median age (8 points)
  const medianAge = school.median_age;
  let agePoints = 0;
  
  if (medianAge !== null && medianAge !== undefined) {
    if (medianAge > 52) {
      agePoints = 8;
      factors.push(`Aging population (${medianAge.toFixed(1)} years)`);
    } else if (medianAge > 48) {
      agePoints = 6;
      factors.push(`Older population (${medianAge.toFixed(1)} years)`);
    } else if (medianAge > 45) {
      agePoints = 4;
    } else if (medianAge > 42) {
      agePoints = 2;
    }
  }
  
  score += agePoints;
  details.medianAge = {points: agePoints, value: medianAge};
  
  // 3. ECONOMIC DISTRESS (20 points max)
  
  // Poverty rate (8 points)
  const povertyRate = school.poverty_rate;
  let povertyPoints = 0;
  
  if (povertyRate !== null && povertyRate !== undefined) {
    if (povertyRate > 30) {
      povertyPoints = 8;
      factors.push(`Very high poverty (${povertyRate.toFixed(1)}%)`);
    } else if (povertyRate > 25) {
      povertyPoints = 7;
      factors.push(`High poverty (${povertyRate.toFixed(1)}%)`);
    } else if (povertyRate > 20) {
      povertyPoints = 6;
    } else if (povertyRate > 15) {
      povertyPoints = 4;
    } else if (povertyRate > 10) {
      povertyPoints = 2;
    }
  }
  
  score += povertyPoints;
  details.poverty = {points: povertyPoints, value: povertyRate};
  
  // Income (7 points)
  const income = school.income;
  let incomePoints = 0;
  
  if (income !== null && income !== undefined && income > 0) {
    if (income < 40000) {
      incomePoints = 7;
      factors.push(`Low income ($${(income/1000).toFixed(0)}k)`);
    } else if (income < 45000) {
      incomePoints = 6;
    } else if (income < 50000) {
      incomePoints = 5;
    } else if (income < 60000) {
      incomePoints = 3;
    } else if (income < 70000) {
      incomePoints = 1;
    }
  }
  
  score += incomePoints;
  details.income = {points: incomePoints, value: income};
  
  // Unemployment (5 points)
  const unemployment = school.unemployment;
  let unemploymentPoints = 0;
  
  if (unemployment !== null && unemployment !== undefined) {
    if (unemployment > 10) {
      unemploymentPoints = 5;
      factors.push(`High unemployment (${unemployment.toFixed(1)}%)`);
    } else if (unemployment > 8) {
      unemploymentPoints = 4;
    } else if (unemployment > 6) {
      unemploymentPoints = 3;
    } else if (unemployment > 4) {
      unemploymentPoints = 2;
    }
  }
  
  score += unemploymentPoints;
  details.unemployment = {points: unemploymentPoints, value: unemployment};
  
  // 4. GEOGRAPHIC & CONSOLIDATION RISK (15 points max)
  
  // Locale/Rurality (10 points)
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
  } else if (locale === '32') {
    localePoints = 5;
  } else if (locale === '31') {
    localePoints = 4;
  } else if (locale.startsWith('2')) {
    localePoints = locale === '23' ? 1 : 2;
  }
  
  score += localePoints;
  details.locale = {points: localePoints, value: locale};
  
  // School density - consolidation pressure (5 points)
  let densityPoints = 0;
  
  if (nearbySchoolCount >= 5) {
    densityPoints = 5;
    factors.push(`High consolidation risk (${nearbySchoolCount} nearby)`);
  } else if (nearbySchoolCount >= 3) {
    densityPoints = 4;
  } else if (nearbySchoolCount >= 2) {
    densityPoints = 2;
  } else if (nearbySchoolCount >= 1) {
    densityPoints = 1;
  }
  
  score += densityPoints;
  details.schoolDensity = {points: densityPoints, value: nearbySchoolCount};
  
  // SPECIAL MULTIPLIERS AND ADJUSTMENTS
  
  // Extreme vulnerability multiplier (small + rural + declining child pop)
  const extremeVulnerability = 
    enrollmentSizePoints >= 15 && 
    localePoints >= 7 && 
    childPopTrendPoints >= 7;
  
  if (extremeVulnerability) {
    score *= 1.15;
    factors.push('Extreme vulnerability (small + rural + declining)');
  }
  details.extremeVulnerability = extremeVulnerability;
  
  // Multiple high-risk factors convergence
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
  details.highRiskCategories = highRiskCategories;
  
  // Cap at 100
  score = Math.min(score, 100);
  
  // Determine risk category
  let category;
  if (score >= 65) category = 'CRITICAL';
  else if (score >= 45) category = 'HIGH';
  else if (score >= 25) category = 'MODERATE';
  else category = 'LOW';
  
  return {
    score: Math.round(score * 10) / 10,
    category,
    factors,
    details
  };
}
```
```js
// Calculate risk scores for all schools
const schoolRiskScores = demographics
  .filter(d => {
    // Ensure we have required fields and they're valid
    const hasNcessch = d.ncessch && String(d.ncessch).trim() !== '';
    const hasLat = d.lat && !isNaN(parseFloat(d.lat));
    const hasLon = d.lon && !isNaN(parseFloat(d.lon));
    return hasNcessch && hasLat && hasLon;
  })
  .map(school => {
    // Ensure lat/lon are numbers
    const processedSchool = {
      ...school,
      lat: parseFloat(school.lat),
      lon: parseFloat(school.lon)
    };
    
    const nearbyCount = countNearbySchools(processedSchool, demographics);
    const riskData = calculateSchoolRiskScore(processedSchool, childPop, nearbyCount);
    
    return {
      ncessch: school.ncessch,
      school_name: school.address?.split('-')[0]?.trim() || 'Unknown',
      county: school.county_name,
      level: school.level,
      enrollment: school.enrollment,
      lat: processedSchool.lat,
      lon: processedSchool.lon,
      geoid: school.geoid,
      ...riskData
    };
  })
  .sort((a, b) => b.score - a.score);

console.log("Risk scores calculated for", schoolRiskScores.length, "schools");
console.log("Total demographics records:", demographics.length);
console.log("Records with ncessch:", demographics.filter(d => d.ncessch).length);
console.log("Records with lat/lon:", demographics.filter(d => d.lat && d.lon).length);
console.log("Records with all required fields:", demographics.filter(d => d.ncessch && d.lat && d.lon).length);
if (schoolRiskScores.length > 0) {
  console.log("Top 5 highest risk schools:");
  schoolRiskScores.slice(0, 5).forEach(s => {
    console.log(`- ${s.school_name}: ${s.score} (${s.category})`);
  });
} else {
  console.log("WARNING: No schools met the filtering criteria (need ncessch, lat, and lon)");
}
```
```js
// Calculate county-level statistics
const countyStats = d3.rollup(
  demographics.filter(d => d.county_name && d.lat && d.lon),
  schools => {
    const validIncome = schools.filter(d => d.income && d.income > 0);
    const validPoverty = schools.filter(d => d.poverty_rate !== null && d.poverty_rate !== undefined);
    const validUnemployment = schools.filter(d => d.unemployment !== null && d.unemployment !== undefined);
    const validAge = schools.filter(d => d.median_age && d.median_age > 0);
    const validEnrollment = schools.filter(d => d.enrollment && d.enrollment > 0);
    
    // Calculate child population trend
    const tractGeoidsInCounty = [...new Set(schools.map(d => d.geoid).filter(g => g))];
    const childPopInCounty = childPop.filter(d => tractGeoidsInCounty.includes(d.geoid));
    
    const tractTrends = d3.rollup(
      childPopInCounty,
      tractData => {
        const sorted = tractData.sort((a, b) => a.year - b.year);
        if (sorted.length >= 2) {
          return ((sorted[sorted.length - 1].pop_under_5 - sorted[0].pop_under_5) / sorted[0].pop_under_5) * 100;
        }
        return null;
      },
      d => d.geoid
    );
    
    const validTrends = Array.from(tractTrends.values()).filter(t => t !== null);
    const avgChildPopTrend = validTrends.length > 0 ? d3.mean(validTrends) : null;
    
    // Get latest child population
    const latestYear = d3.max(childPopInCounty, d => d.year);
    const latestChildPop = d3.sum(
      childPopInCounty.filter(d => d.year === latestYear),
      d => d.pop_under_5
    );
    
    // Count rural vs urban schools
    const ruralCount = schools.filter(d => {
      const locale = String(d.locale);
      return locale.startsWith("4") || locale.startsWith("3"); // Rural and Town
    }).length;
    
    const urbanCount = schools.filter(d => {
      const locale = String(d.locale);
      return locale.startsWith("1") || locale.startsWith("2"); // City and Suburb
    }).length;
    
    const ruralPct = (ruralCount / (ruralCount + urbanCount)) * 100 || 0;
    
    // Get risk scores for schools in this county
    const countySchoolScores = schoolRiskScores.filter(s => s.county === schools[0].county_name);
    const avgRiskScore = countySchoolScores.length > 0 
      ? d3.mean(countySchoolScores, s => s.score)
      : null;
    
    const criticalCount = countySchoolScores.filter(s => s.category === 'CRITICAL').length;
    const highCount = countySchoolScores.filter(s => s.category === 'HIGH').length;
    
    return {
      count: schools.length,
      avgIncome: validIncome.length > 0 ? d3.mean(validIncome, d => d.income) : null,
      avgPoverty: validPoverty.length > 0 ? d3.mean(validPoverty, d => d.poverty_rate) : null,
      avgUnemployment: validUnemployment.length > 0 ? d3.mean(validUnemployment, d => d.unemployment) : null,
      avgAge: validAge.length > 0 ? d3.mean(validAge, d => d.median_age) : null,
      avgEnrollment: validEnrollment.length > 0 ? d3.mean(validEnrollment, d => d.enrollment) : null,
      totalEnrollment: d3.sum(validEnrollment, d => d.enrollment),
      avgChildPopTrend,
      latestChildPop,
      ruralPct,
      urbanPct: 100 - ruralPct,
      ruralCount,
      urbanCount,
      avgRiskScore,
      criticalCount,
      highCount
    };
  },
  d => d.county_name
);

console.log("County stats calculated for", countyStats.size, "counties");
```
```js
// Create metric selector
const metric = view(Inputs.select(
  new Map([
    ["Risk Score", "riskscore"],
    ["Median Household Income", "income"],
    ["Poverty Rate", "poverty"],
    ["Unemployment Rate", "unemployment"],
    ["Median Age", "age"],
    ["Population Under 5", "childpop"],
    ["Child Population Trend (10yr)", "childtrend"],
    ["Rural Percentage", "rural"],
    ["School Count", "schoolcount"]
  ]),
  {
    label: "Risk Factor to Display",
    value: "riskscore"
  }
));
```
```js
// Prepare data based on selected metric
const mapData = counties;
const statsMap = countyStats;

const enrichedData = mapData.map(feature => {
  const countyName = feature.properties?.name;
  const stats = countyName ? statsMap.get(countyName) : null;
  
  let value = null;
  
  if (stats) {
    switch(metric) {
      case "riskscore":
        value = stats.avgRiskScore;
        break;
      case "income":
        value = stats.avgIncome;
        break;
      case "poverty":
        value = stats.avgPoverty;
        break;
      case "unemployment":
        value = stats.avgUnemployment;
        break;
      case "age":
        value = stats.avgAge;
        break;
      case "childpop":
        value = stats.latestChildPop;
        break;
      case "childtrend":
        value = stats.avgChildPopTrend;
        break;
      case "rural":
        value = stats.ruralPct;
        break;
      case "schoolcount":
        value = stats.count;
        break;
    }
  }
  
  return {
    ...feature,
    value,
    stats,
    name: countyName
  };
}).filter(d => d.value !== null && !isNaN(d.value));

console.log("Map data prepared:", enrichedData.length, "counties with data");
```
```js
// Define color schemes and formatting for each metric
const metricConfig = {
  riskscore: {
    label: "Average Risk Score",
    format: d => d3.format(".1f")(d),
    scheme: "reds",
    reverse: false,
    interpretation: "Comprehensive closure risk score (0-100) based on current enrollment, demographics, and economics",
    riskDirection: "higher"
  },
  income: {
    label: "Median Household Income",
    format: d => `$${d3.format(",.0f")(d)}`,
    scheme: "blues",
    reverse: false,
    interpretation: "Lower income areas may have fewer resources for school maintenance and are at higher risk",
    riskDirection: "lower"
  },
  poverty: {
    label: "Poverty Rate",
    format: d => `${d3.format(".1f")(d)}%`,
    scheme: "reds",
    reverse: false,
    interpretation: "Higher poverty rates correlate with declining enrollment and school closures",
    riskDirection: "higher"
  },
  unemployment: {
    label: "Unemployment Rate",
    format: d => `${d3.format(".1f")(d)}%`,
    scheme: "oranges",
    reverse: false,
    interpretation: "Higher unemployment indicates economic distress and population decline",
    riskDirection: "higher"
  },
  age: {
    label: "Median Age",
    format: d => `${d3.format(".1f")(d)} years`,
    scheme: "purples",
    reverse: false,
    interpretation: "Higher median age suggests fewer school-age children and declining enrollment",
    riskDirection: "higher"
  },
  childpop: {
    label: "Population Under 5",
    format: d => d3.format(",.0f")(d),
    scheme: "greens",
    reverse: true,
    interpretation: "Lower child population indicates reduced future enrollment pressure",
    riskDirection: "lower"
  },
  childtrend: {
    label: "Child Population Trend (10-year)",
    format: d => `${d > 0 ? '+' : ''}${d3.format(".1f")(d)}%`,
    scheme: "rdylgn",
    reverse: true,
    interpretation: "Declining child population is a leading indicator of future enrollment problems",
    riskDirection: "negative"
  },
  rural: {
    label: "Rural School Percentage",
    format: d => `${d3.format(".0f")(d)}%`,
    scheme: "ylgnbu",
    reverse: false,
    interpretation: "Rural schools face unique challenges: smaller enrollment, aging populations, and limited resources",
    riskDirection: "higher"
  },
  schoolcount: {
    label: "Number of Schools",
    format: d => d3.format(",.0f")(d),
    scheme: "viridis",
    reverse: false,
    interpretation: "Areas with more schools may face consolidation pressure to improve efficiency",
    riskDirection: "complex"
  }
};

const config = metricConfig[metric];
```

---

## ${config.label} by County

<div class="interpretation-box">
  <h3>Risk Factor: ${config.label}</h3>
  <p><strong>Interpretation:</strong> ${config.interpretation}</p>
  
  <h4>Current Snapshot Risk Factors:</h4>
  <ul style="margin-top: 0.5rem; line-height: 1.8;">
    <li><strong>Enrollment Size & Viability (35 pts):</strong> Current enrollment and student-teacher ratio efficiency</li>
    <li><strong>Demographics & Future Pipeline (30 pts):</strong> Child population trends, current under-5 population, and median age</li>
    <li><strong>Economic Distress (20 pts):</strong> Poverty rate, household income, and unemployment</li>
    <li><strong>Geographic & Consolidation Risk (15 pts):</strong> Rural/urban location and nearby school density</li>
  </ul>
  
  <p style="margin-top: 1rem;"><strong>Score Ranges:</strong> CRITICAL (65-100), HIGH (45-64), MODERATE (25-44), LOW (0-24)</p>
  <p style="font-size: 0.9rem; margin-top: 0.5rem;"><em>Note: This analysis uses current snapshot data only, without historical enrollment trends.</em></p>
</div>

```js
// Create the choropleth map
const choropleth = Plot.plot({
  width: 1000,
  height: 800,
  projection: {
    type: "albers",
    domain: {type: "FeatureCollection", features: mapData}
  },
  color: {
    type: "quantile",
    n: 7,
    scheme: config.scheme,
    reverse: config.reverse,
    legend: true,
    label: config.label,
    tickFormat: config.format
  },
  marks: [
    Plot.geo(enrichedData, {
      fill: "value",
      stroke: "#333",
      strokeWidth: 0.5,
      title: d => `${d.name}\n${config.label}: ${config.format(d.value)}\n${d.stats?.count || 0} schools`,
      tip: true
    })
  ]
});

display(choropleth);
```

---

## Key Statistics Summary

```js
const summaryStats = enrichedData.map(d => ({
  "Area": d.name,
  [config.label]: config.format(d.value),
  "Schools": d.stats?.count || 0,
  "Total Enrollment": d.stats?.totalEnrollment ? d3.format(",.0f")(d.stats.totalEnrollment) : "N/A",
  "Critical Risk Schools": d.stats?.criticalCount || 0,
  "High Risk Schools": d.stats?.highCount || 0
})).sort((a, b) => {
  const valA = enrichedData.find(x => x.name === a.Area)?.value || 0;
  const valB = enrichedData.find(x => x.name === b.Area)?.value || 0;
  
  // Sort by risk level
  if (config.riskDirection === "higher" || config.riskDirection === "negative") {
    return valB - valA; // Higher values = more risk
  } else {
    return valA - valB; // Lower values = more risk
  }
});

display(Inputs.table(summaryStats, {
  header: {
    "Area": "County (Ranked by Risk)",
    [config.label]: config.label,
    "Schools": "# Schools",
    "Total Enrollment": "Total Students",
    "Critical Risk Schools": "Critical",
    "High Risk Schools": "High"
  }
}));
```

---

## Individual School Risk Scores

View detailed risk scores for individual schools, sorted by closure risk.
```js
const riskCategoryFilter = view(Inputs.select(
  ["All", "CRITICAL", "HIGH", "MODERATE", "LOW"],
  {
    label: "Filter by Risk Category",
    value: "All"
  }
));
```
```js
const filteredSchools = riskCategoryFilter === "All" 
  ? schoolRiskScores 
  : schoolRiskScores.filter(s => s.category === riskCategoryFilter);

const schoolTable = filteredSchools.slice(0, 100).map(s => ({
  "School": s.school_name,
  "County": s.county,
  "Level": s.level,
  "Enrollment": s.enrollment,
  "Risk Score": s.score.toFixed(1),
  "Category": s.category,
  "Key Factors": s.factors.slice(0, 3).join("; ")
}));

display(Inputs.table(schoolTable, {
  rows: 50,
  header: {
    "School": "School Name",
    "County": "County",
    "Level": "Level",
    "Enrollment": "Students",
    "Risk Score": "Score (0-100)",
    "Category": "Risk",
    "Key Factors": "Primary Risk Factors"
  }
}));
```

---

## Risk Score Distribution
```js
const riskHistogram = Plot.plot({
  width: 800,
  height: 400,
  marginLeft: 60,
  x: {label: "Risk Score", domain: [0, 100]},
  y: {label: "Number of Schools", grid: true},
  color: {
    domain: ["LOW", "MODERATE", "HIGH", "CRITICAL"],
    range: ["#28a745", "#ffc107", "#fd7e14", "#8B0000"]
  },
  marks: [
    Plot.rectY(
      schoolRiskScores,
      Plot.binX(
        {y: "count", fill: (d) => {
          const scores = d.map(s => s.score);
          const avgScore = d3.mean(scores);
          if (avgScore >= 65) return "CRITICAL";
          if (avgScore >= 45) return "HIGH";
          if (avgScore >= 25) return "MODERATE";
          return "LOW";
        }},
        {x: "score", thresholds: 20}
      )
    ),
    Plot.ruleY([0])
  ]
});

display(riskHistogram);
```

---

## Risk Score Statistics
```js
const scoreStats = schoolRiskScores.length > 0 ? {
  "Total Schools": schoolRiskScores.length,
  "Average Score": d3.mean(schoolRiskScores, d => d.score).toFixed(1),
  "Median Score": d3.median(schoolRiskScores, d => d.score).toFixed(1),
  "CRITICAL (65-100)": schoolRiskScores.filter(s => s.category === 'CRITICAL').length,
  "HIGH (45-64)": schoolRiskScores.filter(s => s.category === 'HIGH').length,
  "MODERATE (25-44)": schoolRiskScores.filter(s => s.category === 'MODERATE').length,
  "LOW (0-24)": schoolRiskScores.filter(s => s.category === 'LOW').length
} : {
  "Total Schools": 0,
  "Average Score": "N/A",
  "Median Score": "N/A",
  "CRITICAL (65-100)": 0,
  "HIGH (45-64)": 0,
  "MODERATE (25-44)": 0,
  "LOW (0-24)": 0
};

if (schoolRiskScores.length === 0) {
  display(html`<div style="background: #fff3cd; border: 1px solid #ffc107; padding: 1rem; border-radius: 4px; margin: 1rem 0;">
    <strong>No school data available.</strong> Check that demographics.csv contains schools with valid coordinates (lat/lon) and ncessch values.
  </div>`);
}

display(html`
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin: 2rem 0;">
    ${Object.entries(scoreStats).map(([key, value]) => html`
      <div style="background: #f5f5f5; padding: 1.5rem; border-radius: 8px; text-align: center;">
        <div style="font-size: 2rem; font-weight: bold; color: ${
          key.includes('CRITICAL') ? '#8B0000' :
          key.includes('HIGH') ? '#fd7e14' :
          key.includes('MODERATE') ? '#ffc107' :
          key.includes('LOW') ? '#28a745' :
          '#333'
        };">${value}</div>
        <div style="font-size: 0.9rem; color: #666; margin-top: 0.5rem;">${key}</div>
      </div>
    `)}
  </div>
`);
```

---

## Understanding the Risk Score Methodology

<div class="risk-explanation">

### Current Snapshot Risk Scoring (0-100 Points)

This methodology focuses on **present-day vulnerability indicators** without relying on potentially unreliable historical data.

**1. Enrollment Size & Operational Viability (35 points)**
- **Current enrollment (20 pts):** Small schools face economies of scale challenges
  - Elementary <50, Middle <75, High <100 = maximum risk
- **Student-teacher ratio (15 pts):** Very low ratios (<8:1) indicate inefficiency
  - Suggests underutilization or operational challenges

**2. Demographics & Future Pipeline (30 points)**
- **Child population trend (12 pts):** 10-year trend in population under age 5
  - Decline >30% = critical future enrollment pressure
- **Current child population (10 pts):** Today's preschool = tomorrow's students
  - <50 children under 5 in census tract = severe pipeline constraint
- **Median age (8 pts):** Community age profile
  - Age >52 indicates limited families with school-age children

**3. Economic Distress Indicators (20 points)**
- **Poverty rate (8 pts):** >30% poverty = severe economic stress
- **Median income (7 pts):** <$40k = limited tax base for school support
- **Unemployment (5 pts):** >10% = economic decline and outmigration risk

**4. Geographic & Consolidation Risk (15 points)**
- **Rural location (10 pts):** Remote rural (locale 43) = highest transportation/maintenance costs
- **School density (5 pts):** 5+ schools within 10 miles = consolidation pressure

### Risk Categories (Revised Thresholds)

| Score | Category | Interpretation | Timeline |
|-------|----------|----------------|----------|
| 65-100 | **CRITICAL** | Multiple severe vulnerabilities present | 1-3 years |
| 45-64 | **HIGH** | Significant closure risk factors | 3-5 years |
| 25-44 | **MODERATE** | Some concerning indicators | 5-10 years |
| 0-24 | **LOW** | Stable on current metrics | 10+ years |

### Red Flag Indicators

**Immediate Concern (Score 65+):**
- Elementary with <50 students in rural area with declining child population
- Any school with <8:1 student-teacher ratio + poverty >25%
- Rural school (<100 students) in tract with <50 children under 5

**High Watch (Score 45-64):**
- Small school (bottom quartile) + child pop decline >15%
- Median age >50 + poverty >20% + rural location
- 3+ nearby schools (consolidation candidate)

### For MRLBA Acquisition Strategy

**Tier 1 Priority (Score 65+):**
- Highest probability of closure within 1-3 years
- Focus on rural locations with land value potential
- Check for accelerating economic decline indicators

**Tier 2 Targets (Score 45-64):**
- Near-term risk (3-5 years)
- Good for advance planning and relationship building
- May have more negotiation time

**Strategic Filters:**
1. Sort by score (highest first)
2. Filter for rural (locale 41-43) 
3. Cross-check child population trends
4. Evaluate county-level economic trajectory
5. Map clusters for regional consolidation plays

**Key Advantages of This Approach:**
- Based on verifiable current data
- No dependency on questionable historical records
- Focuses on structural factors (demographics, economics)
- More conservative risk estimates = better deal flow quality

</div>

<style>
.interpretation-box {
  background: #E15759;
  border: 2px solid #D62728;
  border-radius: 12px;
  padding: 1.5rem 2rem;
  margin: 1.5rem 0;
  font-size: 1rem;
  line-height: 1.6;
  color: #ffffff;
}

.interpretation-box h3 {
  color: #FFD92F;
  font-size: 1.3rem;
  margin-bottom: 0.75rem;
}

.interpretation-box h4 {
  color: #FFD92F;
  font-size: 1.05rem;
  margin-top: 1.5rem;
  margin-bottom: 0.5rem;
}

.interpretation-box ul {
  margin: 0.5rem 0 0 1.5rem;
  padding: 0;
}

.interpretation-box li {
  margin-bottom: 0.5rem;
  color: #ffffff;
}

.interpretation-box strong {
  color: #FFFFCC;
}

.interpretation-box p {
  color: #ffffff;
}

.risk-explanation {
  background: #E15759;
  border: 2px solid #D62728;
  border-radius: 12px;
  padding: 2rem;
  margin: 2rem 0;
  line-height: 1.7;
  color: #ffffff;
}

.risk-explanation h3 {
  color: #FFD92F;
  margin-top: 1.5rem;
  margin-bottom: 1rem;
}

.risk-explanation h3:first-child {
  margin-top: 0;
}

.risk-explanation ul {
  margin-left: 1.5rem;
}

.risk-explanation strong {
  color: #000000;
}

.risk-explanation p {
  color: #ffffff;
}

.risk-explanation table {
  width: 100%;
  margin: 1rem 0;
  border-collapse: collapse;
  background: #ffffff;
}

.risk-explanation table td,
.risk-explanation table th {
  border: 1px solid #cccccc;
  padding: 0.5rem;
  text-align: center;
  color: #000000;
}

.risk-explanation table th {
  background: #e3f2fd;
  color: #000000;
  font-weight: 600;
}

table {
  font-size: 0.9rem;
  background: #ffffff;
  color: #000000;
}

th {
  background: #e3f2fd;
  font-weight: 600;
  padding: 0.75rem;
  color: #000000;
}

td {
  padding: 0.6rem;
  color: #000000;
}

tr:nth-child(even) {
  background: #f8f9fa;
}

tr:hover {
  background: #e3f2fd;
}
</style>

---

## Data Notes

- **Methodology:** Current snapshot analysis using verified demographic and economic data
- **Risk scores:** Calculated using present-day enrollment, demographics, and economic indicators
- **No historical enrollment data:** This analysis deliberately avoids potentially unreliable historical enrollment records
- **Child population trends:** Based on official Census Bureau ACS data (2014-2023)
- **Geographic data:** County-level aggregation of school-level risk scores

*This approach provides conservative, defensible risk estimates based on structural factors rather than historical trends.*