# Story Concept - Audience = MRLBA Staff
---

# Why Maine’s Primary Schools Are Closing
### Maine Redevelopment Land Bank Authority (MRLBA)

**Purpose:**  
Identify, analyze, and anticipate primary school closures across Maine to guide early intervention and redevelopment opportunities.

---

## 🎯 Core Audience

**Jen Litteral and MRLBA staff**, who:

- Need **early identification** of schools that have closed, are closing, or are at risk of closure  
- Want to **understand why** closures happen (patterns, geography, and context)  
- Are looking for **redevelopment opportunities** (adaptive reuse, community space)

---

## 🧩 Story Arc: From Context → Risk → Opportunity

| **Stage** | **Goal** | **Visuals / Components** |
|------------|-----------|---------------------------|
| **A. Context & Scale** | Establish the scope and geography of the issue | • Map of all Maine primary schools (open, closed, at risk)<br>• Timeline of closures over past 10 years<br>• Key metrics: total closed, closure rate by county |
| **B. Causes & Patterns** | Reveal *why* schools close | • Interactive filters showing closure correlates (e.g., population decline, age of facility, funding per pupil)<br>• Scatterplot or parallel coordinates linking causes<br>• County-level heatmap overlaying closures and demographic change |
| **C. Predictive View: Schools at Risk** | Identify *where* closures may occur next | • Choropleth of closure probability (model output)<br>• Confidence intervals or “uncertainty zones” by region<br>• Small-multiples showing contributing features (enrollment trend, age, etc.) |
| **D. Redevelopment Potential** | Highlight *which sites* are good candidates for intervention | • Filterable map of recently closed schools with building square footage, parcel ownership, proximity to utilities, and land use zoning<br>• Overlay with MRLBA’s existing property inventory or brownfield layers |
| **E. Call to Action** | Guide Jen’s next move | • Exportable list or dashboard panel: “Top 10 sites to watch / engage”<br>• Buttons: “View property parcel,” “Open in GIS,” “Contact town planner” |

---

## 🗺️ Dashboard Layout (Main Screen)

### **Navigation**
``Overview | Closures | Risk Forecast | Redevelopment Potential | Data Sources``

---

### **A. Map Panel**

This is the **centerpiece** of the dashboard — an interactive statewide view of Maine’s schools.

| **Layer** | **Description** | **Controls** |
|------------|-----------------|---------------|
| 🟢 **Open schools** | Active primary schools | Toggle on/off |
| 🟠 **At-risk schools** | Predicted risk above threshold (e.g., > 0.6) | Risk slider |
| 🔴 **Recently closed** | Closed within timeframe (configurable 1–5 years) | Time filter |
| 🟣 **Redeveloped sites** | Former schools now repurposed | Checkbox overlay |
| ⚪ **Brownfield layer** | Optional, for environmental overlap | Layer control |

**Interactions**
- **Hover:** name, district, enrollment trend  
- **Click:** detailed popup (stats, trendline, redevelopment readiness)

> Placeholder cell:  
> `map = Plot.plot({...})`  
> *Displays Maine basemap with schools layered by status.*

---

### **B. Side Panel: School Profile**

Appears when a school is selected.

| **Metric** | **Example** |
|-------------|-------------|
| Name | Millinocket Elementary |
| District | RSU 89 |
| Status | Closed 2023 |
| Enrollment trend | ▼ 35% since 2018 |
| Median income (town) | $39,200 |
| Facility age | Built 1952 |
| Redevelopment potential | ⭐ High (near utilities, public transit, town center) |

**Actions**
- “View in GIS”  
- “Download summary (PDF)”  
- “Add to Land Bank project tracker”

> Placeholder cell:  
> `schoolProfile = Inputs.table(selectedSchool)`  

---

### **C. Lower Panel: Trends & Predictors**

Show the **underlying drivers** of closure.

| **Visualization** | **Description** |
|--------------------|-----------------|
| 📉 **Line chart** | Maine student population vs. number of schools (2000–2025) |
| 🧩 **Scatterplot** | Enrollment change vs. building age |
| 🧭 **Heatmap** | Correlation matrix of closure features |
| 🗓️ **Timeline** | Announced vs. actual closure dates (DOE data) |

> Placeholder cells:
> - `enrollmentTrend = Plot.line(...)`  
> - `correlationHeatmap = Plot.cell(...)`  

---

## 🔮 Predictive Model Integration

| **Step** | **Input Data** | **Output** |
|-----------|----------------|-------------|
| 1 | DOE enrollment data (2010–2025) | Enrollment trends |
| 2 | Census demographic data | Population projections |
| 3 | DOE school facility data | Building age, capacity |
| 4 | Local finance data | Per-pupil spending, maintenance backlog |
| 5 | DOE closure dataset (ground truth) | Binary labels (closed/open) |

**Model:** Logistic regression or random forest  
→ Predicts `P(closed_within_2_years)`

**Dashboard Output:**
- Each school receives:  
  - **Risk score** (0–1)  
  - **Confidence level** (Low / Medium / High)  
  - **Map color-coding** based on probability band  

> Placeholder cell:  
> `riskMap = Plot.dot(modelOutput, {...})`

---

## 🧱 Next Steps

1. **Add mock data** (`maine_schools.geojson`, `closures.csv`, `model_output.csv`)  
2. **Implement filters** with `viewof Inputs.select` and `Inputs.range`  
3. **Layer the visuals** (context map → risk → redevelopment)  
4. **Add export actions** (download CSV, link to GIS)  
5. **Refine narrative text** and embed inline insights

---

###### Mockup generated from multiple deep research prompts on land banks, inputting my 5,500 word notes on the interviews with MRLBA staff, and the following prompt:

###### I'm trying to determine who our audience is for our data visualization story about why primary schools in Maine are closing. I want to focus in as tightly as possible to the staff of the Maine Redevelopment Land Bank Authority, which is looking for schools that have recently closed or are about to close. They want to try to intervene as early as possible. Here is what I have so far. Please identify other potential causes of school closure as well as other categories of schools the land bank might be looking for. - If I'm Jen, the head of the MRLBA, I want a view that tells me where schools are that meet one or more of the following criteria: - Schools that closed in the past (configurable timeframe e.g. 1 year) - Schools slated for closure but not yet closed - Schools potentially at risk of closure but closure is not yet announced or known - This requires predictive modeling of some sort - At the very least, we need a profile of the schools that have closed--i.e. what led to their closure? If we can see patterns in the census data that are not directly related to a school, then we might be able to target schools for which we have no data - What are the potential causes of closure? - Budget or financial - Building lifetime, which is a sub-problem of financial. If a town can't afford to rebuild a school that's reached the end of its life, they would have no choice but to send the kids to another district. - Student population (related to overall demographics of the area - need to understand how students are assigned a school region or district) - Staffing challenges. This could also be a sub-problem of financial, or it could be a symptom of being too rural, or some combination. - ???
