# MVP - Story Concept - Audience = MRLBA Staff
---
# 🏫 Understanding Why Maine’s Primary Schools Are Closing
### Maine Redevelopment Land Bank Authority (MRLBA)

**Purpose:**  
Study schools in Maine that have **already closed** to uncover the geographic, demographic, and financial factors that led to those closures.  
By identifying common patterns among these schools, MRLBA can begin to **build a data-driven profile of at-risk schools** — a foundation for future predictive work and early intervention.

---

## 🎯 Core Audience

**Jen Litteral and MRLBA staff**, who:

- Need a **comprehensive view of recently closed schools** across the state  
- Want to **understand what conditions typically precede closure**  
- Are looking for **redevelopment opportunities** (adaptive reuse, housing, or community re-use) in former school sites  

---

## 🧩 Story Arc: From Closure → Pattern → Opportunity

| **Stage** | **Goal** | **Visuals / Components** |
|------------|-----------|---------------------------|
| **A. Closure Overview** | Establish the scope and geography of recent closures | • Map of all Maine primary schools that have closed (configurable timeframe)<br>• Timeline of closures over the past decade<br>• Key metrics: total closed, closure rate by county |
| **B. Common Characteristics** | Explore what closed schools have in common | • Filters for demographic, geographic, and financial variables (e.g., town population, income, facility age)<br>• Scatterplots and correlation matrices linking factors to closure<br>• County-level heatmap of closure density |
| **C. Regional & Temporal Trends** | Examine where and when closures cluster | • Animated timeline map of closures over time<br>• Charts showing regional trends (north/south, coastal/inland)<br>• Time series of statewide enrollment decline vs. closure counts |
| **D. Redevelopment Potential** | Identify which closed sites may be candidates for adaptive reuse | • Map of closed school properties showing parcel, zoning, and ownership<br>• Overlays with brownfield or infrastructure data<br>• “Top 10 opportunities” panel based on redevelopment readiness |
| **E. Future Application** | Frame next steps toward proactive identification | • Summary of closure patterns and risk indicators<br>• Outline of features to test in future predictive model |

---

## 🗺️ Dashboard Layout (Main Screen)

### **Navigation**
``Overview | Closure Patterns | Regional Trends | Redevelopment Potential | Data Sources``

---

### **A. Map Panel: Closed Schools**

This is the **central visualization**, showing all Maine schools that have closed within a configurable timeframe.

| **Layer** | **Description** | **Controls** |
|------------|-----------------|---------------|
| 🔴 **Closed schools** | Schools closed within the selected period (e.g., past 1–10 years) | Timeframe slider |
| 🟣 **Redeveloped sites** | Former schools now repurposed | Checkbox overlay |
| ⚪ **Brownfield layer** | Optional for environmental overlap | Layer control |

**Interactions**
- **Hover:** School name, district, closure year  
- **Click:** Detailed popup with contextual data (e.g., population decline, building age, redevelopment readiness)

> Placeholder cell:  
> `map = Plot.plot({...})`  
> *Displays Maine basemap with closed schools symbolized by year and region.*

---

### **B. Side Panel: School Profile**

Displays details when a school is selected.

| **Metric** | **Example** |
|-------------|-------------|
| Name | Millinocket Elementary |
| District | RSU 89 |
| Status | Closed 2023 |
| Year built | 1952 |
| Building size | 38,000 sq ft |
| Enrollment (final year) | 112 students |
| Town population trend | ▼ 14% since 2010 |
| Median income | $39,200 |
| Redevelopment potential | ⭐ High (near town center, public utilities) |

**Actions**
- “View parcel in GIS”  
- “Download summary (PDF)”  
- “Add to Land Bank tracker”

> Placeholder cell:  
> `schoolProfile = Inputs.table(selectedSchool)`

---

### **C. Closure Patterns & Commonalities**

Explore **shared traits** among closed schools to understand the systemic factors at play.

| **Visualization** | **Description** |
|--------------------|-----------------|
| 📉 **Line chart** | Number of school closures by year |
| 🧭 **Heatmap** | Closure counts by county |
| 🧩 **Scatterplot** | Town population vs. year of closure |
| 🗂️ **Matrix view** | Compare closures by facility age, enrollment, and income group |
| 🧾 **Correlation table** | Quantifies relationships among key features (e.g., population change, facility age, income level) |

> Placeholder cells:
> - `closureTimeline = Plot.line(...)`  
> - `closureHeatmap = Plot.geo(...)`  
> - `correlationMatrix = Plot.cell(...)`

---

### **D. Regional Trends**

Highlight **geographic or temporal clustering** of closures.

| **Visualization** | **Description** |
|--------------------|-----------------|
| 🗺️ **Animated map** | Closure year animation (Map of Maine) |
| 🧮 **Bar chart** | Closures per county |
| 🧭 **Small multiples** | Regional subsets (Coastal vs. Inland, North vs. South) |
| 📊 **Time series** | Enrollment vs. closures over time |

> Placeholder cells:
> - `closuresByRegion = Plot.bar(...)`  
> - `animation = Plot.geo({...})`  

---

### **E. Redevelopment Potential**

Identify **where** closed schools might offer opportunities for redevelopment or adaptive reuse.

| **Visualization** | **Description** |
|--------------------|-----------------|
| 🏘️ **Map overlay** | Closed school parcels + brownfields + infrastructure |
| 📋 **Filter table** | Sort by size, ownership, or proximity to utilities |
| ⭐ **Top sites list** | High redevelopment readiness based on zoning and condition |

> Placeholder cells:
> - `redevelopmentMap = Plot.geo(...)`  
> - `redevelopmentTable = Inputs.table(filteredSites)`  

---

## 🧠 Analytical Focus

**Research Questions:**
1. Where are Maine’s school closures geographically concentrated?  
2. What economic, demographic, or infrastructural traits do closed schools share?  
3. Are there distinct patterns by region, facility age, or population decline?  
4. Which closed school properties are most promising for redevelopment?

---

## 🧱 Next Steps

1. **Compile datasets:**  
   - Maine DOE school directory and closure records  
   - Census demographic and income data  
   - Town boundaries and parcel data  
   - Brownfield site and infrastructure overlays  

2. **Explore closure patterns:**  
   - Analyze correlations and cluster trends among closed schools  
   - Identify common traits that could serve as early indicators  

3. **Visualize results in Observable:**  
   - Interactive map of closed schools  
   - Temporal and regional breakdowns  
   - Redevelopment potential overlays  

4. **Inform the next phase:**  
   Use findings to define variables and data features for future **predictive modeling**.

---

> 🪄 *Tip:* In Observable, all filters and visualizations can be reactive. For example:  
> ```js
> viewof timeframe = Inputs.range([1, 10], {step: 1, label: "Years since closure"})
> filtered = closedSchools.filter(d => d.yearsSinceClosure <= timeframe)
> Plot.plot({marks: [Plot.dot(filtered, {...})]})
> ```

---

**End of current phase:** *Understand why schools have closed and what those closures reveal about Maine’s changing communities.*  
**Next phase:** *Develop early warning indicators for future at-risk schools.*

---


###### Mockup generated from multiple deep research prompts on land banks, inputting my 5,500 word notes on the interviews with MRLBA staff, and the following prompt:

###### I'm trying to determine who our audience is for our data visualization story about why primary schools in Maine are closing. I want to focus in as tightly as possible to the staff of the Maine Redevelopment Land Bank Authority, which is looking for schools that have recently closed or are about to close. They want to try to intervene as early as possible. Here is what I have so far. Please identify other potential causes of school closure as well as other categories of schools the land bank might be looking for. - If I'm Jen, the head of the MRLBA, I want a view that tells me where schools are that meet one or more of the following criteria: - Schools that closed in the past (configurable timeframe e.g. 1 year) - Schools slated for closure but not yet closed - Schools potentially at risk of closure but closure is not yet announced or known - This requires predictive modeling of some sort - At the very least, we need a profile of the schools that have closed--i.e. what led to their closure? If we can see patterns in the census data that are not directly related to a school, then we might be able to target schools for which we have no data - What are the potential causes of closure? - Budget or financial - Building lifetime, which is a sub-problem of financial. If a town can't afford to rebuild a school that's reached the end of its life, they would have no choice but to send the kids to another district. - Student population (related to overall demographics of the area - need to understand how students are assigned a school region or district) - Staffing challenges. This could also be a sub-problem of financial, or it could be a symptom of being too rural, or some combination. - ???
###### Rewrite this to focus only on schools that have already closed. We're not going to do predictive analysis. Instead, the goal is to study those schools that have already closed and try to identify commonalities among them. That might help us build a profile of "at risk" schools that would then enable predictive analysis as a next step.