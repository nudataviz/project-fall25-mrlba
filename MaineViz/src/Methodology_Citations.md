---
title: Methodology, Data Sources, and Citations
---

# Data Sources and Methodology

This page documents the data sources, tools, and analytical methods used to identify patterns in Maine school closures and assess which schools may be at risk.

---

## Methodology

### Analytical Approach

Our analysis identifies patterns in Maine school closures by examining:

- **Historical closure data**: Where and when schools have closed
- **Building characteristics**: Age, size, and location of school facilities
- **Enrollment trends**: Changes in student populations over time
- **Economic context**: Construction costs and funding availability
- **Geographic patterns**: Rural vs. urban distributions

By mapping these factors, we identify common characteristics among closed schools and highlight open schools that share similar profiles.

### Tools & Technologies

- **DuckDB**: Data processing, cleaning, and analysis  (used in the beginning to see large files)
- **Observable Framework**: Interactive web-based visualization platform
- **GeoJSON**: Geographic data format for mapping school locations
- **JavaScript/D3.js**: Custom visualizations and interactivity

---

### Key Visualizations

**Interactive Map: Maine School Closure Analysis**

The primary visualization displays:
- Current open schools with risk assessment indicators
- Historical closure locations and patterns
- Geographic clustering of high-risk schools
- Census tract demographic overlays

**Temporal Analysis: Closure Trends**

Visualizations showing:
- Number of school closures by year
- Trend analysis showing acceleration in recent years
- Enrollment decline patterns over time

---

# Data Sources

## Primary Data Files

<details>
<summary><h3 style="display: inline; cursor: pointer;">1. demographics.csv (Click to Expand)</h3></summary>

**National Center for Education Statistics (NCES) - School Locations & Administrative Data**

**NCES Public Schools (2023-24)**
- URL: https://nces.ed.gov/opengis/rest/services/K12_School_Locations/EDGE_GEOCODE_PUBLICSCH_2324/MapServer
- Provides: School locations and basic information for Maine public schools
- Coverage: All public schools in Maine for 2023-24 school year

**NCES Private Schools (2023-24)**
- URL: https://nces.ed.gov/opengis/rest/services/K12_School_Locations/EDGE_GEOCODE_PRIVATESCH_2324/MapServer
- Provides: School locations for Maine private schools
- Coverage: Private schools in Maine for 2023-24 school year

**NCES Administrative Data (2022-23)**
- URL: https://nces.ed.gov/opengis/rest/services/K12_School_Locations/EDGE_ADMINDATA_PUBLICSCH_2223/MapServer
- Provides: Detailed enrollment, demographics, and administrative data for public schools
- Includes: Student counts, teacher FTE, demographic breakdowns

**US Census Bureau ACS 5-Year Estimates (2023)**
- URL: https://api.census.gov/data/2023/acs/acs5/profile
- Provides: Census tract-level demographics including:
  - Median household income (DP03_0062E)
  - Poverty rate (DP03_0119PE)
  - Unemployment rate (DP03_0128PE)
  - Race and ethnicity (DP05_0037E, DP05_0038E, DP05_0071E)
  - Educational attainment (DP02_0068PE)
  - Age demographics (DP05_0018E, DP05_0001E)

**US Census Bureau Geocoding API**
- URL: https://geocoding.geo.census.gov/geocoder/geographies/addressbatch
- Used for: Geocoding school addresses to obtain census tract and block assignments
- Purpose: Link schools to demographic data at census tract level

</details>

<details>
<summary><h3 style="display: inline; cursor: pointer;">2. tract_child_population.csv (Click to Expand)</h3></summary>

**US Census Bureau ACS 5-Year Estimates (2014-2023)**
- URL: https://api.census.gov/data/{YEAR}/acs/acs5
- Coverage: 10 years of annual data (2014 through 2023)
- Table B01001: Age and Sex
  - Population under 5 years old, male (B01001_003E)
  - Population under 5 years old, female (B01001_027E)
  - Total population (B01001_001E)
- Used for: Tract-level child population trends over time
- Purpose: Identify areas with declining child populations

</details>

<details>
<summary><h3 style="display: inline; cursor: pointer;">3. school_enrollment_timeseries.csv (Click to Expand)</h3></summary>

**NCES Administrative Data - Historical Time Series**
- Sources: Multiple years from 2017-18 through 2022-23
  - EDGE_ADMINDATA_PUBLICSCH_1718
  - EDGE_ADMINDATA_PUBLICSCH_1819
  - EDGE_ADMINDATA_PUBLICSCH_1920
  - EDGE_ADMINDATA_PUBLICSCH_2021
  - EDGE_ADMINDATA_PUBLICSCH_2122
  - EDGE_ADMINDATA_PUBLICSCH_2223
- Coverage: 6 years of time series data
- Includes: Historical enrollment, teacher FTE, student-teacher ratios
- Used for: Enrollment trend analysis and identifying declining schools

</details>

<details>
<summary><h3 style="display: inline; cursor: pointer;">4. epa_sites.csv (Click to Expand)</h3></summary>

**EPA Toxic Release Inventory (TRI)**
- URL: https://data.epa.gov/efservice/tri_facility/state_abbr/ME/rows/0:2000/JSON
- Provides: Contaminated and industrial sites in Maine
- Includes: Facility names, locations, operating status
- Used for: Environmental risk factors and site contamination analysis

</details>

---

## Data Sources by Organization

### National Center for Education Statistics (NCES)
- **Current school locations** (public and private, 2023-24)
- **Historical enrollment data** (6 years: 2017-18 through 2022-23)
- **Administrative data** (enrollment, demographics, staffing)
- **Common Core of Data (CCD)** - Public school universe
- **Private School Universe Survey (PSS)** - Private school data

### US Census Bureau
- **Census tract demographics** (ACS 5-Year 2023)
- **Child population trends** (ACS 5-Year 2014-2023, 10 years)
- **Geocoding services** for geographic assignment
- **Demographic profiles** (income, poverty, unemployment, age, education)

### Environmental Protection Agency (EPA)
- **Toxic Release Inventory** facilities in Maine
- **Environmental contamination data**

---

## Maine Department of Education

**Maine Open and Closed Schools Database**
- URL: https://neo.maine.gov/DOE/neo/Supersearch/ContactSearch/SearchByOpenAndClosedSchools
- Format: Excel spreadsheet (downloaded)
- Provides: Comprehensive list of closed schools with closure dates
- Note: Critical primary source for identifying closed schools

**Maine DOE Data Warehouse**
- URL: https://www.maine.gov/doe/data-reporting/warehouse
- Includes: State-specific school information, district boundaries, enrollment trends
- Used for: State-level context and verification of NCES data

**Summary of Maine School Building Inventory**
- URL: https://www.maine.gov/doe/sites/maine.gov.doe/files/inline-files/Governors%20Commission%20-%20School%20Facility%20Inventory%20Summary%20Report%20-%201.30.2025.pdf
- Used for: Facility condition and infrastructure context

---

## Geographic Reference Data

**Maine Town and Townships Boundary Polygons**
- URL: https://maine.hub.arcgis.com/datasets/maine::maine-town-and-townships-boundary-polygons-feature-1/explore
- Format: GeoJSON/Shapefile
- Used for: Municipal boundary overlays and rural/urban classification

---

## Secondary Sources: Economic & Policy Context

<details>
<summary><h3 style="display: inline; cursor: pointer;">Policy & Infrastructure Reports (Click to Expand)</h3></summary>

**Governor's Commission on School Construction Interim Summary** (April 15, 2025)
- URL: https://www.maine.gov/doe/sites/maine.gov.doe/files/inline-files/Governors%20Commission%20-%20School%20Construction%20Interim%20Summary%20-%204.18.2025.pdf
- Key data: $11 billion total infrastructure need, construction cost trends, funding gap analysis
- Used for: Economic context in narrative

**Maine Forms Commission to Address Aging Infrastructure** (News Center Maine)
- URL: https://www.newscentermaine.com/article/news/education/maine-forms-commission-address-aging-school-infrastructure-crisis/97-f8e82ae0-7989-4770-a613-387c6cafb25f
- Key data: $580 million invested since 2019, ongoing demand exceeding resources
- Used for: Policy context and state response

**Portland Press Herald: 5 Takeaways from Reporting on Maine's School Construction Backlog**
- URL: https://www.pressherald.com/2025/10/02/5-takeaways-from-our-reporting-on-maines-school-construction-backlog/
- Used for: Context on construction funding challenges and backlog

**Essential Programs Services Formula** (Maine Monitor)
- URL: https://themainemonitor.org/essential-programs-services-formula/
- Used for: Understanding state education funding mechanisms and rural school challenges

</details>

<details>
<summary><h3 style="display: inline; cursor: pointer;">Construction Costs & Economics (Click to Expand)</h3></summary>

**Why is Building and Renovating Schools So Expensive?** (Central Maine, September 2024)
- URL: https://www.centralmaine.com/2024/09/22/why-is-building-and-renovating-schools-so-expensive/
- Key data: Construction costs rose from $270/sq ft (2015) to $661/sq ft (2024)
- Used for: Cost escalation visualization and narrative context

**Maine School Building Renovation Expenses** (News Center Maine)
- URL: https://www.newscentermaine.com/article/news/regional/the-maine-monitor/maine-school-building-renovating-expenses-construction-cost/97-2b559e74-d316-4e26-89b5-889a0e85df3d
- Provides: Additional construction cost context and case studies
- Used for: Supporting narrative on economic pressures

**$156 Million Middle School Under Construction** (Maine Monitor, July 2025)
- URL: https://themainemonitor.org/windham-156-million-dollar-school/
- Key data: State funding success rate (9 of 74 applicants), project cost examples
- Used for: Funding competition context

**Bill to Add Hotel Sales Tax for School Construction** (News Center Maine)
- URL: https://www.newscentermaine.com/article/news/education/bill-would-add-hotel-sales-tax-fund-school-construction/97-e1f1449a-36af-4171-9413-503087e4d517
- Provides: Funding formula inequities, rural vs. urban disparities
- Used for: Understanding structural barriers facing rural communities

</details>

## Supplementary Research: Individual School Closures

<details>
<summary><h3 style="display: inline; cursor: pointer;">Individual School Closure Sources (Click to Expand)</h3></summary>

The following sources were used to verify closure dates, fill data gaps, and provide case study context for specific schools:

- **Maine Girls Academy closure**  
  https://www.newscentermaine.com/article/news/local/end-of-an-era-maine-girls-academy-closing-for-good/97-571384933

- **Catherine McAuley High School**  
  https://www.findingschool.com/catherine-mcauley-high-school

- **Bangor Hilltop School**  
  https://bangorhilltopschool.com/

- **Cocoons Day School**  
  https://www.cocoonsdayschool.org/

- **School Around Us Community**  
  https://www.schoolaroundus.org/community

- **MSAD 49 Albion Elementary School**  
  https://www.msad49.org/o/aes

- **Clinton and Benton School History**  
  https://townline.org/up-and-down-the-kennebec-valley-clinton-and-benton-school/

- **Juniper Hill School**  
  https://www.juniperhillschool.org/

- **Alna's Juniper Hill School Reopening**  
  https://lcnme.com/school/alnas-juniper-hill-school-reopens-board-addresses-closure/

- **MMCFC Falcon Auburn**  
  https://www.niche.com/k12/mmcfc-falcon-auburn-me/

- **Margaret Murphy Center Potential Cuts**  
  https://www.wmtw.com/article/families-distressed-about-potential-margaret-murphy-cuts/2012827

- **Toddle Inn Child Care Reviews**  
  https://www.indeed.com/cmp/Toddle-Inn-Child-Care/reviews?fcountry=US&floc=Auburn%2C+ME

- **Maine Legislature Testimony**  
  https://legislature.maine.gov/legis/bills/getTestimonyDoc.asp?id=180932

- **Toddle Inn**  
  https://toddleinn.com/

</details>

---

## Data Limitations

<details>
<summary><h3 style="display: inline; cursor: pointer;">Data Quality Challenges & Known Gaps (Click to Expand)</h3></summary>

### Data Quality Challenges

**Inconsistent Reporting & Incomplete Records**

We encountered significant challenges with data quality and completeness during this project. Maine's school closure data is fragmented across multiple sources with inconsistent formatting, missing closure dates, and incomplete facility information. We have submitted data requests to the Maine Department of Education and continue to advocate for better public data infrastructure.

### Known Gaps and Constraints

**Closure Timing:**
- Some closure dates are approximate or based on last available enrollment data
- Private school closures are significantly under-reported compared to public schools
- Exact closure dates are often unavailable in public records

**Building Condition:**
- Facility condition assessments are not comprehensively available for most schools
- Deferred maintenance data is limited to publicly reported information
- Inspection reports are often not publicly accessible without FOAA requests

**Financial Data:**
- Individual school district budgets and bond vote results require extensive manual research
- State funding application outcomes are not always publicly accessible in real-time
- Historical funding decisions are difficult to track systematically

**Predictive Limitations:**
While our pattern analysis identifies key risk factors, it cannot account for:
- Sudden policy changes or emergency funding
- Unexpected funding sources (federal grants, private donations)
- Community-specific factors not captured in quantitative data
- Successful grassroots efforts to prevent closures
- Political will and local decision-making dynamics

</details>

---

## Citation

When referencing this work, please cite as:

[Rachel Schoenberg, Cody Snow, and Hardik Bisnoi]. (2025). *Maine School Closures: A Predictable Crisis*. Data visualization project for Maine Redevelopment Land Bank Authority.