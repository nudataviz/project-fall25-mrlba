# Maine School Closure Risk Assessment
 
**Interactive tool identifying Maine schools at highest risk of closure in the next 1-5 years**
---
 
## What This Tool Does
 
Predicts which Maine schools are likely to close by analyzing:
- Enrollment trends and school size
- Local child population changes
- Economic distress indicators
- Geographic isolation and consolidation pressure
 
**Output:** Ranked list of high-risk schools with acquisition timing recommendations for MRLBA (Maine Redevelopment Land Bank Authority)
 
## How to Use
 
### View the Dashboard
```bash
git clone https://github.com/nudataviz/project-fall25-RachelSchoenberg.git
cd MaineViz
npm install
npm run dev
```
Open browser to `http://localhost:3000`
 
### Navigate the Tool
- **Home**: Overview and key findings
- **High-Risk Schools Report**: Complete ranked list with risk scores and factors
- **Methodology**: Data sources and risk scoring details
 
### Interpret Risk Scores
- **CRITICAL (65-100)**: Likely closure in 1-3 years. Begin due diligence
- **HIGH (45-64)**: Likely closure in 3-5 years. Monitor and build relationships
- **Risk Factors**: Each school shows specific vulnerabilities (e.g., "Very small elementary (42 students)", "Sharp child pop decline (-28%)")
 
---
 
## Problem We're Solving
 
MRLBA acquires vacant properties for redevelopment but had **no systematic way to identify schools before they close**. By the time closures are announced, acquisition opportunities are often missed. This tool enables proactive positioning.
 
## Key Findings
 
- **${CRITICAL_COUNT} schools** at CRITICAL risk
- **${HIGH_COUNT} schools** at HIGH risk
- Rural elementary schools <50 students face highest closure probability
- Child population declined 20%+ in highest-risk census tracts
 
## Data Sources
 
- **NCES**: School enrollment, demographics, locations (2017-2023)
- **US Census**: Tract-level child population trends (10-year historical)
- **Maine DOE**: Historical school closures database
- **EPA**: Environmental contamination sites
 
## Technology
 
- **Observable Framework** - Interactive visualization platform
- **D3.js** - Custom charts and maps
- **Risk Model** - Multi-factor weighted scoring (0-100 scale)
 
## Repository Structure
```
MaineViz/
├── src/
│   ├── index.md                   # Dashboard home + interactive map
│   ├── Risk_Assessment.md         # MRLBA risk report
|   ├── Background_Info.md         # Risk report background information
│   └── Methodology_Citations.md   # Documentation
└── data/
    ├── demographics.csv           
    ├── school_enrollment_timeseries.csv
    ├── epa_sites.csv
    └── tract_child_population.csv
```
 
## Team
 
**CS7250 Information Visualization - Fall 2025**
 
| Name | Role |
|------|------|
| Rachel Schoenberg | Team Lead |
| Cody Snow | Member |
| Hardik Bishnoi | Member |
 
**Stakeholders:** Jen Litteral & Dan Black (Maine Redevelopment Land Bank Authority)
 
---
 
**Institution:** The Roux Institute  
**Course:** CS7250 Information Visualization: Theory & Applications with Philip Bogdon