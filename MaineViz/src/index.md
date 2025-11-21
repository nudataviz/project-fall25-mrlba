---
title: Maine School Closures, A Predictable Crisis
---

# Maine School Closures: A Predictable Crisis

Maine's rural communities are losing their schools. Rising construction costs, aging infrastructure, and limited funding are converging to make closures inevitable—but predictable. 

**By understanding the pattern, we can identify schools at risk and act before these community assets are lost.**

[Main interactive map: MaineSchoolVisualization.md aka Open + Closed schools *See DataInfo.md for mor of my explanation]

---

## The Pattern

Over the past decade, Maine has seen a steady stream of school closures, concentrated in rural communities with aging buildings. When we map these closures and examine what these schools have in common, a clear pattern emerges.

[Visualization Idea: Building age histogram  aka showing concentration of schools built 1950s-1970s, with closed schools highlighted]

### What Closed Schools Have in Common

Most closed schools share these characteristics:

- **Built 1950s-1970s**: Now 50-75 years old, these buildings are reaching end-of-life simultaneously
- **Small enrollment**: Typically under 200 students, making per-student costs unsustainable  
- **Rural location**: Limited tax base to fund major renovations
- **Declining enrollment**: Shrinking student populations over the past decade

**The critical insight:** Schools still open that share these same characteristics are the most likely to close next.

---

## Why This Is Happening Now

Maine's school infrastructure crisis has three converging causes that are accelerating closures:

### Skyrocketing Construction Costs

Construction costs per square foot for elementary schools rose from **$270 in 2015 to $661 in 2024**—a 145% increase in just nine years. For a typical school building, renovation costs now regularly exceed $100 million.

[Visualization Idea: Construction cost timeline 2015-2024]

### The $11 Billion Funding Gap

The estimated cost to replace or renovate all Maine schools is **$11 billion**—equal to the state's entire biennial budget. Meanwhile, only **9 of 74 schools** (12%) received state construction funding in the last cycle. For the 88% denied funding, the choice becomes stark: fund massive projects through local property taxes or close the school.

### A Generation of Buildings Failing Simultaneously

Many of Maine's schools were built during a post-war construction boom in the 1950s-1970s. These buildings are now 50-75 years old and showing their age: outdated electrical systems, inadequate HVAC, failing roofs, accessibility issues requiring expensive remediation.

Agnes Gray Elementary School, built in 1890, closed abruptly in February 2024 after inspections found critical safety concerns. Students were displaced to two nearby schools while awaiting repairs that the Oxford Hills School District ultimately cannot afford. This pattern—a school operating until it suddenly cannot—is becoming increasingly common.

---

## Rural Communities at Greatest Risk

The crisis hits rural Maine particularly hard. The state's funding formula benefits urban areas with "big schools in a small geographic area," while rural districts face higher per-student costs serving fewer children spread across larger areas.

[Visualization Idea: Map with rural/urban overlay or simple rural vs. urban comparison]

Adding to this challenge, property values have risen much faster than incomes in rural Maine. Waterfront and second-home development has inflated property values while year-round residents often live on modest or fixed incomes. Communities appear "wealthy" on paper but lack the actual tax base to fund $100+ million school construction projects.

**The result:** Rural schools with aging infrastructure are closing at higher rates, and the pattern is accelerating.

---

## Explore the Data

Use the filters below to identify schools that match the closure pattern:

[Interactive map with toggle filters:]
- ☐ Built 1950-1979
- ☐ Rural location
- ☐ Enrollment under 200
- ☐ Enrollment declining (if data available)

*Toggle filters to see which open schools share characteristics with closed schools*

---

## Schools by Closure Timeline

[Visualization idea: Timeline showing number of closures by year]

Closures have accelerated in recent years, with the pace increasing as more schools built in the 1950s-1970s reach critical age. If current trends continue, we can expect this acceleration to persist as the remaining buildings from this construction era reach end-of-life.

---

## The Human Impact

School closures ripple through entire communities:

- **Students** face longer commutes and larger class sizes while losing connection to their community anchor
- **School staff** confront relocation or job loss
- **Town governments** grapple with property tax implications and loss of community identity
- **Families** lose a gathering place that often serves as the heart of small towns

**But closure doesn't have to mean loss.** Strategic acquisition of school buildings—before or immediately after closure—can preserve these structures as community assets. From community centers to affordable housing, health clinics to workforce training facilities, former schools can continue serving rural Maine in new ways.

---

## Opportunity for Intervention

The predictability of this pattern creates opportunity. By identifying at-risk schools before closure becomes inevitable, we can:

- **Engage proactively** with communities facing difficult decisions
- **Preserve buildings** through strategic acquisition before or immediately after closure
- **Maintain community assets** rather than losing them to demolition or inappropriate development
- **Enable adaptive reuse** that continues to serve rural communities

### Key Indicators to Watch

Schools showing these signs are likely closure candidates within 2-5 years:

- Built 1950s-1970s with documented maintenance issues  
- Enrollment under 200 and declining  
- Rural location with limited tax base  
- Failed bond votes or state funding applications  
- Within 10 miles of another school (easy consolidation)

The window for intervention is narrow—typically 12-24 months from closure discussion to building vacancy. Early identification is critical.

---

## About This Project

This visualization combines school location data, enrollment trends, building ages, and closure patterns to identify where Maine school closures are most likely to occur.

**Purpose:** Enable the Maine Redevelopment Land Bank Authority and partners to identify schools at risk of closure for strategic acquisition and community asset preservation.

**The Question:** Can we predict school closures accurately enough to intervene before these community assets are lost?

[Explore our data sources & methodology →](./DataInfo)

---

*Developed for the Maine Redevelopment Land Bank Authority. For detailed data sources and methodology, see our [Data & Methodology](./DataInfo) page.*


```js
// load here to get the download started, as it takes 10+ seconds
const demographics = await FileAttachment("demographics.csv").csv({typed: true});
const childPop = await FileAttachment("tract_child_population.csv").csv({typed: true});
const enrollmentHistory = await FileAttachment("school_enrollment_timeseries.csv").csv({typed: true});
const epaSites = await FileAttachment("epa_sites.csv").csv({typed: true});
```