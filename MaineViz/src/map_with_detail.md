---
title: Maine Schools Interactive Map
---

Visual map of all Maine schools with detailed demographic and performance data.

```js
import * as Plot from "npm:@observablehq/plot";
import {feature} from "npm:topojson-client";

// Load all our datasets 
const demographics = await FileAttachment("data/demographics.csv").csv({typed: true});
const epaSites = await FileAttachment("data/epa_sites.csv").csv({typed: true});
const childPop = await FileAttachment("data/tract_child_population.csv").csv({typed: true});
const enrollmentHistory = await FileAttachment("data/school_enrollment_timeseries.csv").csv({typed: true});

// Load county boundaries
const us = await fetch("https://cdn.jsdelivr.net/npm/us-atlas@3/counties-10m.json").then(r => r.json());
const counties = feature(us, us.objects.counties)
  .features
  .filter(d => d.id.startsWith("23"));

// Helper functions
function distance(lat1, lon1, lat2, lon2) {
  const R = 3959;
  const dLat = (lat2 - lat1) * Math.PI / 180;
  const dLon = (lon2 - lon1) * Math.PI / 180;
  const a = Math.sin(dLat/2) * Math.sin(dLat/2) +
            Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) *
            Math.sin(dLon/2) * Math.sin(dLon/2);
  const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
  return R * c;
}

function formatStatus(status) {
  const statuses = {"1": "Currently operational", "2": "Closed", "3": "Future", "4": "Inactive"};
  return statuses[status] || status || "N/A";
}

// Prepare schools with EPA proximity
const schools = demographics
  .filter(d => d.lat && d.lon && d.address)
  .map(school => ({
    ...school,
    nearEPA: epaSites.some(site => distance(school.lat, school.lon, site.lat, site.lon) < 2)
  }));
```

```js
import * as Inputs from "npm:@observablehq/inputs";

// Risk factor weight controls
const enrollmentDeclineWeight = view(Inputs.range([0, 10], {
  label: "Enrollment Decline Weight",
  step: 0.5,
  value: 3
}));

const childPopDeclineWeight = view(Inputs.range([0, 10], {
  label: "Child Population Decline Weight",
  step: 0.5,
  value: 2
}));

const epaProximityWeight = view(Inputs.range([0, 10], {
  label: "EPA Site Proximity Weight",
  step: 0.5,
  value: 1.5
}));

const povertyWeight = view(Inputs.range([0, 10], {
  label: "Poverty Rate Weight",
  step: 0.5,
  value: 2
}));

const educationWeight = view(Inputs.range([0, 10], {
  label: "Low Education Weight",
  step: 0.5,
  value: 1.5
}));

const unemploymentWeight = view(Inputs.range([0, 10], {
  label: "Unemployment Weight",
  step: 0.5,
  value: 2
}));

// Filters
const ownershipFilter = view(Inputs.checkbox(
  ["Public", "Private"],
  {label: "School Type", value: ["Public", "Private"]}
));

const epaFilter = view(Inputs.checkbox(
  ["Near EPA sites", "Not near EPA sites"],
  {label: "Environmental Status", value: ["Near EPA sites", "Not near EPA sites"]}
));
```

```js
// Calculate risk scores for each school
console.log("Total schools before risk calculation:", schools.length);

const schoolsWithRisk = schools.map(school => {
  let riskScore = 0;
  let riskFactors = [];
  
  // 1. Enrollment decline (if data available)
  const enrollmentData = school.ncessch ? 
    enrollmentHistory.filter(d => d.ncessch === school.ncessch).sort((a, b) => a.year - b.year) : [];
  
  if (enrollmentData.length > 1) {
    const enrollTrend = ((enrollmentData[enrollmentData.length - 1].enrollment - enrollmentData[0].enrollment) / enrollmentData[0].enrollment * 100);
    if (enrollTrend < -10) {
      riskScore += enrollmentDeclineWeight;
      riskFactors.push(`Enrollment declining (${enrollTrend.toFixed(1)}%)`);
    }
  }
  
  // 2. Child population decline (if data available)
  const tractData = school.geoid ? 
    childPop.filter(d => d.geoid === school.geoid).sort((a, b) => a.year - b.year) : [];
  
  if (tractData.length > 0) {
    const childPopTrend = ((tractData[tractData.length - 1].pop_under_5 - tractData[0].pop_under_5) / tractData[0].pop_under_5 * 100);
    if (childPopTrend < -5) {
      riskScore += childPopDeclineWeight;
      riskFactors.push(`Child population declining (${childPopTrend.toFixed(1)}%)`);
    }
  }
  
  // 3. EPA site proximity
  if (school.nearEPA) {
    riskScore += epaProximityWeight;
    riskFactors.push("Near EPA brownfield site");
  }
  
  // 4. Poverty rate (higher is riskier)
  if (school.poverty_rate && school.poverty_rate > 15) {
    const povertyFactor = Math.min((school.poverty_rate - 15) / 20, 1); // Normalize 15-35% to 0-1
    riskScore += povertyWeight * povertyFactor;
    riskFactors.push(`High poverty (${school.poverty_rate.toFixed(1)}%)`);
  }
  
  // 5. Education level (lower bachelor's degree attainment is riskier)
  if (school.bachelors_degree && school.bachelors_degree < 20) {
    const educationFactor = Math.min((20 - school.bachelors_degree) / 15, 1); // Normalize 5-20% to 0-1
    riskScore += educationWeight * educationFactor;
    riskFactors.push(`Low education (${school.bachelors_degree.toFixed(1)}% bachelor's)`);
  }
  
  // 6. Unemployment rate (higher is riskier)
  if (school.unemployment && school.unemployment > 5) {
    const unemploymentFactor = Math.min((school.unemployment - 5) / 10, 1); // Normalize 5-15% to 0-1
    riskScore += unemploymentWeight * unemploymentFactor;
    riskFactors.push(`High unemployment (${school.unemployment.toFixed(1)}%)`);
  }
  
  // Normalize to 0-10 scale
  const maxPossibleScore = enrollmentDeclineWeight + childPopDeclineWeight + epaProximityWeight + 
                           povertyWeight + educationWeight + unemploymentWeight;
  const normalizedRisk = maxPossibleScore > 0 ? (riskScore / maxPossibleScore) * 10 : 0;
  
  return {
    ...school,
    riskScore: Math.min(normalizedRisk, 10) || 0, // Ensure we don't get NaN
    riskFactors
  };
});

console.log("Schools with risk calculated:", schoolsWithRisk.length);
console.log("Sample risk scores:", schoolsWithRisk.slice(0, 5).map(s => ({
  name: s.address?.split(' - ')[0],
  riskScore: s.riskScore,
  factors: s.riskFactors
})));

// Apply filters
const filteredSchools = schoolsWithRisk.filter(d => {
  const ownershipMatch = ownershipFilter.includes(d.school_type);
  const epaMatch = 
    (epaFilter.includes("Near EPA sites") && d.nearEPA) ||
    (epaFilter.includes("Not near EPA sites") && !d.nearEPA);
  
  return ownershipMatch && epaMatch;
});

console.log("Filtered schools:", filteredSchools.length);
console.log("Sample filtered school coords:", filteredSchools.slice(0, 3).map(s => ({
  name: s.address?.split(' - ')[0],
  lat: s.lat,
  lon: s.lon,
  riskScore: s.riskScore
})));
```

<div class="grid grid-cols-4" style="margin-bottom: 1.5rem;">
  <div class="card">
    <h2 style="font-size: 2rem; margin: 0;">${filteredSchools.length}</h2>
    <p style="color: #666; margin: 0.5rem 0 0 0;">Schools Shown</p>
  </div>
  <div class="card">
    <h2 style="font-size: 2rem; margin: 0;">${filteredSchools.filter(d => d.school_type === 'Public').length}</h2>
    <p style="color: #666; margin: 0.5rem 0 0 0;">Public Schools</p>
  </div>
  <div class="card">
    <h2 style="font-size: 2rem; margin: 0;">${filteredSchools.filter(d => d.school_type === 'Private').length}</h2>
    <p style="color: #666; margin: 0.5rem 0 0 0;">Private Schools</p>
  </div>
  <div class="card">
    <h2 style="font-size: 2rem; margin: 0;">${filteredSchools.filter(d => d.nearEPA).length}</h2>
    <p style="color: #666; margin: 0.5rem 0 0 0;">Near EPA Sites</p>
  </div>
</div>

```js
// Map with pointer interaction
console.log("Creating map with filteredSchools:", filteredSchools.length);

const map = Plot.plot({
  width: 975,
  height: 700,
  projection: ({width, height}) => d3.geoAlbers()
    .rotate([75, 0])
    .center([0, 45])
    .translate([width / 2, height / 2])
    .fitExtent([[20, 20], [width - 20, height - 20]], {
      type: "MultiPoint",
      coordinates: filteredSchools.map(d => [d.lon, d.lat])
    }),
  color: {
    type: "linear",
    domain: [0, 10],
    range: ["#28a745", "#ffc107", "#dc3545"],
    legend: true,
    label: "Closure Risk Score"
  },
  marks: [
    Plot.geo(counties, {
      fill: "#f5f5f5",
      stroke: "#999",
      strokeWidth: 1
    }),
    Plot.dot(filteredSchools, {
      x: "lon",
      y: "lat",
      r: 5,
      fill: "riskScore",
      stroke: "#fff",
      strokeWidth: 1.5,
      // Make dots respond to pointer events
      pointerEvents: "all",
      cursor: "pointer",
      title: d => `${d.address.split(" - ")[0]}\nRisk Score: ${d.riskScore.toFixed(1)}/10\nClick for details`
    })
  ]
});

console.log("Map created:", map);
console.log("Map SVG element:", map.tagName);
console.log("Map has SVG child:", map.querySelector("svg"));
console.log("SVG viewBox:", map.querySelector("svg")?.getAttribute("viewBox"));
console.log("SVG width/height:", map.querySelector("svg")?.getAttribute("width"), map.querySelector("svg")?.getAttribute("height"));
console.log("Number of circles in map:", map.querySelectorAll("circle").length);

// Apply zoom with scale-invariant dot size and tooltip fix
function zoom(chart) {
  // Find the main map SVG (not the legend)
  const svgs = chart.querySelectorAll("svg");
  let mapSvg = null;
  
  // The map SVG will be larger than the legend SVG
  for (const svg of svgs) {
    const width = parseFloat(svg.getAttribute("width"));
    if (width > 500) { // Map is 975px, legend is 240px
      mapSvg = svg;
      break;
    }
  }
  
  if (!mapSvg) {
    console.error("Could not find map SVG!");
    return chart;
  }
  
  console.log("Found map SVG:", mapSvg.getAttribute("width"), "x", mapSvg.getAttribute("height"));
  
  // creates an intermediary layer which takes the transform
  const g = document.createElementNS("http://www.w3.org/2000/svg", "g");
  for (const s of [...mapSvg.children]) g.appendChild(s);
  mapSvg.appendChild(g);
  
  // Find all circles (school dots) and store their original radius and stroke width
  const circles = g.querySelectorAll("circle");
  const originalRadii = Array.from(circles).map(c => parseFloat(c.getAttribute("r")));
  const originalStrokes = Array.from(circles).map(c => parseFloat(c.getAttribute("stroke-width")) || 0);
  
  console.log("Found circles for zoom:", circles.length);
  
  // Store current transform for tooltip positioning
  let currentTransform = d3.zoomIdentity;
  
  const zoomBehavior = d3
    .zoom()
    .on("zoom", ({ transform }) => {
      currentTransform = transform;
      g.setAttribute("transform", transform);
      // Scale down both radius and stroke width to keep them constant visual size
      circles.forEach((circle, i) => {
        circle.setAttribute("r", originalRadii[i] / transform.k);
        circle.setAttribute("stroke-width", originalStrokes[i] / transform.k);
      });
    });
  
  d3.select(mapSvg).call(zoomBehavior);
  
  // Add tooltip handling that accounts for zoom
  const tooltip = d3.select("body").append("div")
    .style("position", "absolute")
    .style("background", "rgba(0, 0, 0, 0.8)")
    .style("color", "white")
    .style("padding", "8px 12px")
    .style("border-radius", "4px")
    .style("font-size", "14px")
    .style("pointer-events", "none")
    .style("opacity", 0)
    .style("z-index", 1000);
  
  circles.forEach(circle => {
    circle.addEventListener("mouseenter", (e) => {
      const title = circle.querySelector("title")?.textContent || circle.getAttribute("aria-label");
      if (title) {
        tooltip
          .style("opacity", 1)
          .html(title.replace(/\n/g, "<br>"));
      }
    });
    
    circle.addEventListener("mousemove", (e) => {
      tooltip
        .style("left", (e.pageX + 10) + "px")
        .style("top", (e.pageY - 28) + "px");
    });
    
    circle.addEventListener("mouseleave", () => {
      tooltip.style("opacity", 0);
    });
  });
  
  return chart;
}

const zoomedMap = zoom(map);
console.log("Zoom applied to map");
console.log("ZoomedMap element:", zoomedMap);
console.log("ZoomedMap children count:", zoomedMap.children.length);
console.log("ZoomedMap has SVG:", zoomedMap.querySelector("svg"));

// Create detail panel container
const detailPanel = document.createElement("div");
detailPanel.id = "detail-panel";
detailPanel.className = "detail-panel";
detailPanel.innerHTML = `
  <div style="display: flex; align-items: center; justify-content: center; min-height: 500px;">
    <div style="text-align: center; color: #999;">
      <p style="font-size: 3rem; margin: 0;">📍</p>
      <p>Click on a school to view details</p>
    </div>
  </div>
`;

// Function to render school details
function renderSchoolDetails(school) {
  const nearbySites = epaSites
    .map(site => ({
      ...site,
      distance: distance(school.lat, school.lon, site.lat, site.lon)
    }))
    .filter(site => site.distance < 2)
    .sort((a, b) => a.distance - b.distance)
    .slice(0, 3);

  // Get enrollment history for this school
  const enrollmentData = school.ncessch ? 
    enrollmentHistory.filter(d => d.ncessch === school.ncessch).sort((a, b) => a.year - b.year) : 
    [];

  // Get child population time series for this school's tract
  const tractData = school.geoid ? 
    childPop.filter(d => d.geoid === school.geoid).sort((a, b) => a.year - b.year) : 
    [];

  // Calculate trends
  const enrollTrend = enrollmentData.length > 1 ? 
    ((enrollmentData[enrollmentData.length - 1].enrollment - enrollmentData[0].enrollment) / enrollmentData[0].enrollment * 100) : 
    null;

  const childPopTrend = tractData.length > 0 ? 
    ((tractData[tractData.length - 1].pop_under_5 - tractData[0].pop_under_5) / tractData[0].pop_under_5 * 100) : 
    null;

  let epaSitesHTML = '';
  if (nearbySites.length > 0) {
    const sitesListHTML = nearbySites.map(site => `
      <div style="font-size: 0.85em; margin-top: 0.5rem;">
        ${site.site_name}<br>
        <span style="color: #666;">${site.status} • ${site.distance.toFixed(2)} mi</span>
      </div>
    `).join('');
    
    epaSitesHTML = `
      <div style="background: #fff3cd; padding: 0.75rem; border-radius: 4px; border-left: 4px solid #dc3545; margin-top: 1rem;">
        <strong>⚠️ ${nearbySites.length} EPA Site${nearbySites.length > 1 ? 's' : ''}</strong>
        ${sitesListHTML}
      </div>
    `;
  }

  // let lunchProgramHTML = '';
  // if (school.school_type === "Public" && school.total_frl) {
  //   lunchProgramHTML = `
  //     <div class="detail-section">
  //       <h4>Lunch Program</h4>
  //       <table class="detail-table">
  //         <tr><th>Free/Reduced</th><td>${school.total_frl.toLocaleString()}</td></tr>
  //         <tr><th>FRL Rate</th><td>${school.enrollment ? ((school.total_frl / school.enrollment) * 100).toFixed(1) : "N/A"}%</td></tr>
  //         <tr><th>Teachers (FTE)</th><td>${school.fte || "N/A"}</td></tr>
  //       </table>
  //     </div>
  //   `;
  // }

  // Create combined trend chart
  let trendChartHTML = '';
  if (enrollmentData.length > 1 && tractData.length > 1) {
    // Normalize both datasets to percentages (base year = 100)
    const enrollmentNormalized = enrollmentData.map((d, i) => ({
      year: d.year,
      value: (d.enrollment / enrollmentData[0].enrollment) * 100,
      series: "Enrollment"
    }));
    
    const popNormalized = tractData.map((d, i) => ({
      year: d.year,
      value: (d.pop_under_5 / tractData[0].pop_under_5) * 100,
      series: "Children <5"
    }));
    
    const combinedData = [...enrollmentNormalized, ...popNormalized];
    
    // Determine if converging or diverging
    const enrollmentFirst = enrollmentNormalized[0].value;
    const enrollmentLast = enrollmentNormalized[enrollmentNormalized.length - 1].value;
    const popFirst = popNormalized[0].value;
    const popLast = popNormalized[popNormalized.length - 1].value;
    
    // Calculate gap in percentage points (not ratio to avoid division by zero)
    const initialGap = Math.abs(enrollmentFirst - popFirst);
    const finalGap = Math.abs(enrollmentLast - popLast);
    const isConverging = finalGap < initialGap;
    const gapChange = (finalGap - initialGap).toFixed(1); // Absolute change in percentage points
    
    // Determine trend direction
    const enrollmentTrend = enrollmentLast > enrollmentFirst ? "Increasing" : "Decreasing";
    const popTrend = popLast > popFirst ? "Increasing" : "Decreasing";
    
    const chart = Plot.plot({
      width: 280,
      height: 150,
      marginTop: 30,
      marginRight: 60,
      marginBottom: 30,
      marginLeft: 40,
      x: {label: null, tickFormat: d => d.toString()},
      y: {label: "Index (base year = 100)", grid: true},
      color: {
        domain: ["Enrollment", "Children <5"],
        range: ["#007bff", "#28a745"],
        legend: true
      },
      marks: [
        Plot.lineY(combinedData, {x: "year", y: "value", stroke: "series", strokeWidth: 2}),
        Plot.dot(combinedData, {x: "year", y: "value", fill: "series", r: 3}),
        // Simple trend lines (first to last point)
        Plot.line([enrollmentNormalized[0], enrollmentNormalized[enrollmentNormalized.length - 1]], {x: "year", y: "value", stroke: "#007bff", strokeOpacity: 0.4, strokeWidth: 2, strokeDasharray: "5,5"}),
        Plot.line([popNormalized[0], popNormalized[popNormalized.length - 1]], {x: "year", y: "value", stroke: "#28a745", strokeOpacity: 0.4, strokeWidth: 2, strokeDasharray: "5,5"}),
        Plot.ruleY([100], {stroke: "#ccc", strokeDasharray: "4,4"})
      ]
    });
    
    const trendIcon = isConverging ? "↔️" : "↕️";
    const trendText = isConverging ? "Converging" : "Diverging";
    const trendColor = isConverging ? "#28a745" : "#dc3545";
    
    trendChartHTML = `
      <div class="detail-section">
        <h4>
          Enrollment vs. Child Population 
          <span style="color: ${trendColor}; font-size: 0.9em;">${trendIcon} ${trendText}</span>
        </h4>
        <div style="font-size: 0.7em; color: #666; margin-bottom: 0.5rem;">
          <span style="color: #007bff;">📈 Enrollment: ${enrollmentTrend}</span> (${enrollTrend !== null ? `${enrollTrend > 0 ? '+' : ''}${enrollTrend.toFixed(1)}%` : 'N/A'}) | 
          <span style="color: #28a745;">📈 Children <5: ${popTrend}</span> (${childPopTrend !== null ? `${childPopTrend > 0 ? '+' : ''}${childPopTrend.toFixed(1)}%` : 'N/A'})
        </div>
        <div style="font-size: 0.65em; color: #888; margin-bottom: 0.5rem;">
          Gap ${Math.abs(parseFloat(gapChange)) < 0.1 ? 'stable' : (parseFloat(gapChange) < 0 ? 'narrowed' : 'widened')} ${Math.abs(gapChange)} pts
        </div>
        ${chart.outerHTML}
      </div>
    `;
  } else if (enrollmentData.length > 1) {
    const chart = Plot.plot({
      width: 280,
      height: 120,
      marginTop: 20,
      marginRight: 10,
      marginBottom: 30,
      marginLeft: 40,
      x: {label: null, tickFormat: d => d.toString()},
      y: {label: "Students", grid: true},
      marks: [
        Plot.lineY(enrollmentData, {x: "year", y: "enrollment", stroke: "#007bff", strokeWidth: 2}),
        Plot.dot(enrollmentData, {x: "year", y: "enrollment", fill: "#007bff", r: 3}),
        Plot.ruleY([0])
      ]
    });
    trendChartHTML = `
      <div class="detail-section">
        <h4>Enrollment Trend ${enrollTrend !== null ? `(${enrollTrend > 0 ? '+' : ''}${enrollTrend.toFixed(1)}%)` : ''}</h4>
        ${chart.outerHTML}
      </div>
    `;
  } else if (tractData.length > 1) {
    const chart = Plot.plot({
      width: 280,
      height: 120,
      marginTop: 20,
      marginRight: 10,
      marginBottom: 30,
      marginLeft: 40,
      x: {label: null, tickFormat: d => d.toString()},
      y: {label: "Children <5", grid: true},
      marks: [
        Plot.lineY(tractData, {x: "year", y: "pop_under_5", stroke: "#28a745", strokeWidth: 2}),
        Plot.dot(tractData, {x: "year", y: "pop_under_5", fill: "#28a745", r: 3}),
        Plot.ruleY([0])
      ]
    });
    trendChartHTML = `
      <div class="detail-section">
        <h4>Area Children Under 5 ${childPopTrend !== null ? `(${childPopTrend > 0 ? '+' : ''}${childPopTrend.toFixed(1)}%)` : ''}</h4>
        ${chart.outerHTML}
      </div>
    `;
  }

  detailPanel.innerHTML = `
    <h3 style="margin-top: 0; color: #333; border-bottom: 2px solid #007bff; padding-bottom: 0.5rem; font-size: 0.95rem;">
      ${school.address.split(' - ')[0]}
    </h3>
    <p style="font-size: 0.75em; color: #666; margin-top: 0.25rem;">
      ${school.address.split(' - ')[1] || ''}
    </p>
    
    <div class="detail-section" style="background: ${school.riskScore > 7 ? '#ffebee' : school.riskScore > 4 ? '#fff3e0' : '#e8f5e9'}; padding: 0.75rem; border-radius: 4px; margin-top: 1rem;">
      <h4 style="margin: 0 0 0.5rem 0; color: ${school.riskScore > 7 ? '#c62828' : school.riskScore > 4 ? '#ef6c00' : '#2e7d32'};">
        Closure Risk Score: ${school.riskScore.toFixed(1)}/10
      </h4>
      ${school.riskFactors.length > 0 ? `
        <div style="font-size: 0.75em; color: #666;">
          <strong>Risk Factors:</strong>
          <ul style="margin: 0.25rem 0; padding-left: 1.25rem;">
            ${school.riskFactors.map(f => `<li>${f}</li>`).join('')}
          </ul>
        </div>
      ` : '<p style="font-size: 0.75em; color: #666; margin: 0;">No significant risk factors identified.</p>'}
    </div>
    
    <div class="detail-section">
      <h4>School Profile</h4>
      <table class="detail-table">
        <tr><th>Type</th><td>${school.school_type}</td></tr>
        <tr><th>Status</th><td>${formatStatus(school.status)}</td></tr>
        <tr><th>Enrollment</th><td>${school.enrollment?.toLocaleString() || "N/A"}</td></tr>
        <tr><th>Grades</th><td>${school.grade_low || "?"}-${school.grade_high || "?"}</td></tr>
      </table>
    </div>
    
    ${epaSitesHTML}
    
    <div class="detail-section">
      <h4>Demographics</h4>
      <table class="detail-table">
        <tr><th>Median Income</th><td>$${school.income?.toLocaleString() || "N/A"}</td></tr>
        <tr><th>Poverty Rate</th><td>${school.poverty_rate?.toFixed(1) || "N/A"}%</td></tr>
        <tr><th>Unemployment</th><td>${school.unemployment?.toFixed(1) || "N/A"}%</td></tr>
        <tr><th>Bachelor's Degree</th><td>${school.bachelors_degree?.toFixed(1) || "N/A"}%</td></tr>
      </table>
    </div>
        
    ${trendChartHTML}
    
    <a href="/census" style="display: block; margin-top: 1rem; padding: 0.5rem; background: #007bff; color: white; text-decoration: none; border-radius: 4px; text-align: center; font-weight: 600; font-size: 0.85rem;">
      View Complete Analysis →
    </a>
  `;
}
//    ${lunchProgramHTML}

// Listen to Plot's pointer events on the SVG
zoomedMap.addEventListener("click", (event) => {
  // Find which school dot was clicked by checking the circles
  const circles = zoomedMap.querySelectorAll("circle");
  const clickedCircle = event.target;
  
  if (clickedCircle.tagName === "circle") {
    const index = Array.from(circles).indexOf(clickedCircle);
    if (index >= 0 && index < filteredSchools.length) {
      renderSchoolDetails(filteredSchools[index]);
    }
  }
});

// Create container with map and detail panel side by side
const container = document.createElement("div");
container.style.cssText = "display: grid; grid-template-columns: 1fr 300px; gap: 2rem; align-items: start;";
container.appendChild(zoomedMap);
container.appendChild(detailPanel);

console.log("Container created with children:", container.children.length);
console.log("ZoomedMap dimensions:", zoomedMap.getBBox ? zoomedMap.getBBox() : "N/A");

// Return the container to display it
display(container);
```

<style>
.detail-panel {
  background: white;
  border: 1px solid #ddd;
  border-radius: 8px;
  padding: 1rem;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.detail-section {
  margin-top: 0.75rem;
  padding-top: 0.5rem;
  border-top: 1px solid #f0f0f0;
}

.detail-section:first-of-type {
  border-top: none;
  padding-top: 0;
}

.detail-section h4 {
  font-size: 0.8rem;
  color: #555;
  margin: 0 0 0.5rem 0;
  font-weight: 600;
}

.detail-table {
  width: 100%;
  font-size: 0.75rem;
}

.detail-table th {
  text-align: left;
  color: #666;
  font-weight: 500;
  padding: 0.25rem 0;
  width: 55%;
}

.detail-table td {
  text-align: right;
  font-weight: 600;
  padding: 0.25rem 0;
}

.detail-table tr:not(:last-child) {
  border-bottom: 1px solid #f5f5f5;
}
</style>
