---
toc: false
---

<style>
#observablehq-main, #observablehq-center { max-width: none; margin: 0; padding: 0; }
.layout { display: grid; grid-template-columns: 1fr 520px; gap: 1rem; min-height: calc(100vh - 4rem); padding: 1rem; box-sizing: border-box; }
.map-section { background: #f5f5f5; border-radius: 8px; overflow: hidden; position: relative; display: flex; align-items: center; justify-content: center; }
.right-panel { display: grid; grid-template-rows: auto auto 1fr; gap: 1rem; width: 520px; flex-shrink: 0; }
.card { background: #fff; border: 1px solid #ddd; border-radius: 8px; padding: 1rem; overflow-x: hidden; }
.card h3 { margin: 0 0 0.75rem; font-size: 1rem; color: #333; }
.risk-gradient { height: 80px; background: linear-gradient(90deg, green, yellow, red); border-radius: 4px; }
fieldset { border: 1px solid #ddd; border-radius: 4px; padding: 0.75rem; margin: 0; }
legend { font-size: 0.85rem; font-weight: 600; color: #555; padding: 0 0.5rem; }
.control-row { margin-bottom: 0.5rem; }
.control-row:last-child { margin-bottom: 0; }
</style>

```js
import * as Plot from "npm:@observablehq/plot";
import * as Inputs from "npm:@observablehq/inputs";
import {feature} from "npm:topojson-client";

const demographics = await FileAttachment("data/demographics.csv").csv({typed: true});
const epaSites = await FileAttachment("data/epa_sites.csv").csv({typed: true});
const childPop = await FileAttachment("data/tract_child_population.csv").csv({typed: true});
const enrollmentHistory = await FileAttachment("data/school_enrollment_timeseries.csv").csv({typed: true});
const us = await fetch("https://cdn.jsdelivr.net/npm/us-atlas@3/counties-10m.json").then(r => r.json());
const counties = feature(us, us.objects.counties).features.filter(d => d.id.startsWith("23"));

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

function formatLocale(code) {
  const locales = {
    "11": "City: Large", "12": "City: Midsize", "13": "City: Small",
    "21": "Suburb: Large", "22": "Suburb: Midsize", "23": "Suburb: Small",
    "31": "Town: Fringe", "32": "Town: Distant", "33": "Town: Remote",
    "41": "Rural: Fringe", "42": "Rural: Distant", "43": "Rural: Remote"
  };
  return locales[code] || code || "N/A";
}

function determineSchoolLevel(gradeLow, gradeHigh) {
  const gradeMap = {"PK": -1, "KG": 0, "K": 0, "1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10, "11": 11, "12": 12};
  const low = gradeMap[gradeLow] ?? 0;
  const high = gradeMap[gradeHigh] ?? 12;
  if (high <= 6 && low <= 0) return "Elementary";
  if (low >= 5 && high <= 8) return "Middle";
  if (low >= 9 && high <= 12) return "High";
  if (low <= 0 && high >= 9) return "Multi-Level";
  return "Other";
}

const schools = demographics
  .filter(d => d.lat && d.lon && d.address)
  .map(school => ({
    ...school,
    nearEPA: epaSites.some(site => distance(school.lat, school.lon, site.lat, site.lon) < 2),
    schoolLevel: determineSchoolLevel(school.grade_low, school.grade_high),
    localeText: formatLocale(school.locale)
  }));

const schoolLevelInput = Inputs.checkbox(
  ["Elementary", "Middle", "High", "Multi-Level", "Other"],
  {label: "School Level", value: ["Elementary", "Middle", "High", "Multi-Level", "Other"]}
);
const schoolLevelFilter = Generators.input(schoolLevelInput);

const ownershipInput = Inputs.checkbox(
  ["Public", "Private"],
  {label: "School Type", value: ["Public", "Private"]}
);
const ownershipFilter = Generators.input(ownershipInput);

const epaInput = Inputs.checkbox(
  ["Near EPA sites", "Not near EPA sites"],
  {label: "EPA Proximity", value: ["Near EPA sites", "Not near EPA sites"]}
);
const epaFilter = Generators.input(epaInput);

const localeInput = Inputs.checkbox(
  ["City: Large", "City: Midsize", "City: Small", "Suburb: Large", "Suburb: Midsize", "Suburb: Small",
   "Town: Fringe", "Town: Distant", "Town: Remote", "Rural: Fringe", "Rural: Distant", "Rural: Remote"],
  {label: "Locale", value: ["City: Large", "City: Midsize", "City: Small", "Suburb: Large", "Suburb: Midsize", "Suburb: Small",
   "Town: Fringe", "Town: Distant", "Town: Remote", "Rural: Fringe", "Rural: Distant", "Rural: Remote"]}
);
const localeFilter = Generators.input(localeInput);

const minRiskInput = Inputs.range([0, 10], {label: "Min Risk Score", step: 0.5, value: 0});
const minRiskScore = Generators.input(minRiskInput);

const enrollmentWeightInput = Inputs.range([0, 10], {label: "Enrollment Decline", step: 0.5, value: 10});
const enrollmentDeclineWeight = Generators.input(enrollmentWeightInput);

const childPopWeightInput = Inputs.range([0, 10], {label: "Child Pop Decline", step: 0.5, value: 10});
const childPopDeclineWeight = Generators.input(childPopWeightInput);

const povertyWeightInput = Inputs.range([0, 10], {label: "Poverty Rate", step: 0.5, value: 0});
const povertyWeight = Generators.input(povertyWeightInput);

const educationWeightInput = Inputs.range([0, 10], {label: "Low Education", step: 0.5, value: 0});
const educationWeight = Generators.input(educationWeightInput);

const unemploymentWeightInput = Inputs.range([0, 10], {label: "Unemployment", step: 0.5, value: 0});
const unemploymentWeight = Generators.input(unemploymentWeightInput);
```

```js
const schoolsWithRisk = schools.map(school => {
  let riskScore = 0;
  let riskFactors = [];
  
  const enrollmentData = school.ncessch ? 
    enrollmentHistory.filter(d => d.ncessch === school.ncessch).sort((a, b) => a.year - b.year) : [];
  
  if (enrollmentData.length > 1) {
    const enrollTrend = ((enrollmentData[enrollmentData.length - 1].enrollment - enrollmentData[0].enrollment) / enrollmentData[0].enrollment * 100);
    if (enrollTrend < -10) {
      riskScore += enrollmentDeclineWeight;
      riskFactors.push(`Enrollment declining (${enrollTrend.toFixed(1)}%)`);
    }
  }
  
  const tractData = school.geoid ? 
    childPop.filter(d => d.geoid === school.geoid).sort((a, b) => a.year - b.year) : [];
  
  if (tractData.length > 0) {
    const childPopTrend = ((tractData[tractData.length - 1].pop_under_5 - tractData[0].pop_under_5) / tractData[0].pop_under_5 * 100);
    if (childPopTrend < -5) {
      riskScore += childPopDeclineWeight;
      riskFactors.push(`Child population declining (${childPopTrend.toFixed(1)}%)`);
    }
  }
  
  if (school.poverty_rate && school.poverty_rate > 15) {
    const povertyFactor = Math.min((school.poverty_rate - 15) / 20, 1);
    riskScore += povertyWeight * povertyFactor;
    riskFactors.push(`High poverty (${school.poverty_rate.toFixed(1)}%)`);
  }
  
  if (school.bachelors && school.bachelors < 20) {
    const educationFactor = Math.min((20 - school.bachelors) / 15, 1);
    riskScore += educationWeight * educationFactor;
    riskFactors.push(`Low education (${school.bachelors.toFixed(1)}% bachelor's)`);
  }
  
  if (school.unemployment && school.unemployment > 5) {
    const unemploymentFactor = Math.min((school.unemployment - 5) / 10, 1);
    riskScore += unemploymentWeight * unemploymentFactor;
    riskFactors.push(`High unemployment (${school.unemployment.toFixed(1)}%)`);
  }
  
  const maxPossibleScore = enrollmentDeclineWeight + childPopDeclineWeight + povertyWeight + educationWeight + unemploymentWeight;
  const normalizedRisk = maxPossibleScore > 0 ? (riskScore / maxPossibleScore) * 10 : 0;
  
  return { ...school, riskScore: Math.min(normalizedRisk, 10) || 0, riskFactors };
});

const filteredSchools = schoolsWithRisk.filter(d => {
  const levelMatch = schoolLevelFilter.includes(d.schoolLevel);
  const ownershipMatch = ownershipFilter.includes(d.school_type);
  const epaMatch = (epaFilter.includes("Near EPA sites") && d.nearEPA) || (epaFilter.includes("Not near EPA sites") && !d.nearEPA);
  const localeMatch = localeFilter.includes(d.localeText);
  const riskMatch = d.riskScore >= minRiskScore;
  return levelMatch && ownershipMatch && epaMatch && localeMatch && riskMatch;
});

const mapPlot = Plot.plot({
  width: 500,
  height: 600,
  projection: ({width, height}) => d3.geoAlbers()
    .rotate([69, 0])
    .center([0, 45.5])
    .translate([width / 2, height / 2])
    .fitExtent([[20, 20], [width - 20, height - 20]], {type: "FeatureCollection", features: counties}),
  color: {
    type: "linear",
    domain: [0, 10],
    range: ["green", "yellow", "red"],
    legend: true,
    label: "Risk Score"
  },
  marks: [
    Plot.geo(counties, {fill: "#f5f5f5", stroke: "#999", strokeWidth: 1}),
    Plot.text(counties, Plot.geoCentroid({text: d => d.properties.name, fill: "#666", fontSize: 9, stroke: "white", strokeWidth: 3})),
    Plot.dot(filteredSchools, {
      x: "lon", y: "lat", r: 5, fill: "riskScore", stroke: "#fff", strokeWidth: 1.5,
      tip: true, title: d => `${d.address.split(" - ")[0]}\nRisk: ${d.riskScore.toFixed(1)}/10`
    })
  ]
});

function addZoom(chart) {
  const svg = chart.querySelector("svg");
  if (!svg) return chart;
  
  // Wrap all content in a group for transforming
  const g = document.createElementNS("http://www.w3.org/2000/svg", "g");
  while (svg.firstChild) g.appendChild(svg.firstChild);
  svg.appendChild(g);
  
  const circles = g.querySelectorAll("circle");
  const labels = g.querySelectorAll("text");
  const origR = [...circles].map(c => +c.getAttribute("r") || 5);
  const origS = [...circles].map(c => +c.getAttribute("stroke-width") || 1.5);
  const origF = [...labels].map(t => parseFloat(getComputedStyle(t).fontSize) || 9);
  const origTS = [...labels].map(t => +t.getAttribute("stroke-width") || 3);
  
  const zoom = d3.zoom()
    .scaleExtent([0.5, 8])
    .on("zoom", ({transform}) => {
      g.setAttribute("transform", transform);
      circles.forEach((c, i) => {
        c.setAttribute("r", origR[i] / transform.k);
        c.setAttribute("stroke-width", origS[i] / transform.k);
      });
      labels.forEach((l, i) => {
        l.style.fontSize = `${origF[i] / transform.k}px`;
        l.setAttribute("stroke-width", origTS[i] / transform.k);
      });
    });
  
  d3.select(svg)
    .call(zoom)
    .on("wheel", (e) => e.preventDefault());
  
  return chart;
}

const map = addZoom(mapPlot);

const maxWeight = enrollmentDeclineWeight + childPopDeclineWeight + povertyWeight + educationWeight + unemploymentWeight;

const algoTooltip = html`<div style="position:absolute;top:1rem;right:1rem;z-index:10;">
  <button id="algo-btn" style="width:36px;height:36px;border-radius:50%;background:white;border:2px solid #1a73e8;cursor:pointer;font-size:1.1rem;box-shadow:0 2px 8px rgba(0,0,0,0.15);">ℹ️</button>
  <div id="algo-tooltip" style="display:none;position:absolute;top:45px;right:0;width:380px;background:white;border:2px solid #1a73e8;border-radius:8px;padding:1rem;box-shadow:0 4px 16px rgba(0,0,0,0.2);font-size:0.75rem;">
    <h4 style="margin:0 0 0.75rem;color:#1a73e8;font-size:0.9rem;border-bottom:2px solid #1a73e8;padding-bottom:0.5rem;">📊 School Closure Risk Algorithm</h4>
    <p style="font-size:0.7rem;color:#666;margin:0 0 0.75rem;font-style:italic;">Note: Default weights are for demonstration purposes and should be validated by domain experts.</p>
    <div style="background:#f5f5f5;padding:0.75rem;border-radius:6px;margin-bottom:0.75rem;">
      <p style="margin:0 0 0.5rem;font-weight:600;font-size:0.8rem;">Normalized Risk Score (0-10):</p>
      <div style="font-family:monospace;font-size:0.7rem;line-height:1.6;">
        <strong>Raw Score</strong> = <br>
        &nbsp;&nbsp;(<span style="color:#dc3545;">Enrollment Decline</span> × <strong>${enrollmentDeclineWeight}</strong>) + <br>
        &nbsp;&nbsp;(<span style="color:#dc3545;">Child Pop Decline</span> × <strong>${childPopDeclineWeight}</strong>) + <br>
        &nbsp;&nbsp;(<span style="color:#f59e0b;">Poverty Rate</span> × <strong>${povertyWeight}</strong>) + <br>
        &nbsp;&nbsp;(<span style="color:#f59e0b;">Low Education</span> × <strong>${educationWeight}</strong>) + <br>
        &nbsp;&nbsp;(<span style="color:#f59e0b;">Unemployment</span> × <strong>${unemploymentWeight}</strong>)
        <br><br>
        <strong>Normalized</strong> = (Raw / <strong>${maxWeight || 1}</strong>) × 10
      </div>
    </div>
    <div style="font-size:0.7rem;line-height:1.5;color:#555;">
      <p style="margin:0 0 0.3rem;font-weight:600;">Factor Definitions:</p>
      <p style="margin:0 0 0.2rem;padding-left:0.5rem;"><strong style="color:#dc3545;">Enrollment Decline:</strong> 1 if >10% drop, else 0</p>
      <p style="margin:0 0 0.2rem;padding-left:0.5rem;"><strong style="color:#dc3545;">Child Pop Decline:</strong> 1 if >5% drop in tract's under-5 pop, else 0</p>
      <p style="margin:0 0 0.2rem;padding-left:0.5rem;"><strong style="color:#f59e0b;">Poverty Rate:</strong> 0-1 normalized (15-35% range)</p>
      <p style="margin:0 0 0.2rem;padding-left:0.5rem;"><strong style="color:#f59e0b;">Low Education:</strong> 0-1 normalized (5-20% bachelor's)</p>
      <p style="margin:0;padding-left:0.5rem;"><strong style="color:#f59e0b;">Unemployment:</strong> 0-1 normalized (5-15% range)</p>
    </div>
  </div>
</div>`;

algoTooltip.querySelector("#algo-btn").addEventListener("mouseenter", () => {
  algoTooltip.querySelector("#algo-tooltip").style.display = "block";
});
algoTooltip.querySelector("#algo-btn").addEventListener("mouseleave", (e) => {
  const tooltip = algoTooltip.querySelector("#algo-tooltip");
  if (!tooltip.contains(e.relatedTarget)) tooltip.style.display = "none";
});
algoTooltip.querySelector("#algo-tooltip").addEventListener("mouseleave", () => {
  algoTooltip.querySelector("#algo-tooltip").style.display = "none";
});
```

<div class="layout">
  <div class="map-section">${map}${algoTooltip}</div>
  <div class="right-panel">
    <div class="card">
      <h3 style="color:#1a73e8;border-bottom:2px solid #1a73e8;padding-bottom:0.5rem;">Maine School Closure Risk (${filteredSchools.length} schools)</h3>
      <p style="font-size:0.75rem;color:#666;margin:0.5rem 0 1rem;font-style:italic;">💡 Click on any school dot to view detailed information</p>
      <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:1rem;font-size:0.75rem;">
        <div>
          <div style="font-weight:600;margin-bottom:0.5rem;">🎯 Risk Distribution</div>
          <div style="display:flex;justify-content:space-between;padding:0.2rem 0;border-bottom:1px solid #eee;">
            <span style="color:#22c55e;">● Low (0-3.3)</span>
            <strong>${filteredSchools.filter(s => s.riskScore <= 3.3).length}</strong>
          </div>
          <div style="display:flex;justify-content:space-between;padding:0.2rem 0;border-bottom:1px solid #eee;">
            <span style="color:#eab308;">● Medium (3.4-6.6)</span>
            <strong>${filteredSchools.filter(s => s.riskScore > 3.3 && s.riskScore <= 6.6).length}</strong>
          </div>
          <div style="display:flex;justify-content:space-between;padding:0.2rem 0;">
            <span style="color:#ef4444;">● High (6.7-10)</span>
            <strong>${filteredSchools.filter(s => s.riskScore > 6.6).length}</strong>
          </div>
        </div>
        <div>
          <div style="font-weight:600;margin-bottom:0.5rem;">👥 Enrollment Stats</div>
          <div style="display:flex;justify-content:space-between;padding:0.2rem 0;border-bottom:1px solid #eee;">
            <span>Total Students</span>
            <strong>${d3.sum(filteredSchools, s => s.enrollment || 0).toLocaleString()}</strong>
          </div>
          <div style="display:flex;justify-content:space-between;padding:0.2rem 0;border-bottom:1px solid #eee;">
            <span>Average per School</span>
            <strong>${Math.round(d3.mean(filteredSchools, s => s.enrollment || 0) || 0)}</strong>
          </div>
          <div style="display:flex;justify-content:space-between;padding:0.2rem 0;">
            <span>Avg Risk Score</span>
            <strong>${(d3.mean(filteredSchools, s => s.riskScore) || 0).toFixed(1)}</strong>
          </div>
        </div>
        <div>
          <div style="font-weight:600;margin-bottom:0.5rem;">🌍 Classification</div>
          <div style="display:flex;justify-content:space-between;padding:0.2rem 0;border-bottom:1px solid #eee;">
            <span>Near EPA Sites</span>
            <strong>${filteredSchools.filter(s => s.nearEPA).length}</strong>
          </div>
          <div style="display:flex;justify-content:space-between;padding:0.2rem 0;border-bottom:1px solid #eee;">
            <span>Public Schools</span>
            <strong>${filteredSchools.filter(s => s.school_type === "Public").length}</strong>
          </div>
          <div style="display:flex;justify-content:space-between;padding:0.2rem 0;">
            <span>Private Schools</span>
            <strong>${filteredSchools.filter(s => s.school_type === "Private").length}</strong>
          </div>
        </div>
      </div>
    </div>
    <div class="card" style="overflow-y:auto;">
      <fieldset>
        <legend>Filters</legend>
        <div class="control-row">${schoolLevelInput}</div>
        <div class="control-row">${ownershipInput}</div>
        <div class="control-row">${epaInput}</div>
        <div class="control-row">${localeInput}</div>
        <div class="control-row">${minRiskInput}</div>
      </fieldset>
      <fieldset style="margin-top:1rem;">
        <legend>Risk Weights</legend>
        <div class="control-row">${enrollmentWeightInput}</div>
        <div class="control-row">${childPopWeightInput}</div>
        <div class="control-row">${povertyWeightInput}</div>
        <div class="control-row">${educationWeightInput}</div>
        <div class="control-row">${unemploymentWeightInput}</div>
      </fieldset>
    </div>
  </div>
</div>