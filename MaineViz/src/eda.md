# Exploratory Data Analysis

We just recieved our dataset today, 10/16, so we haven't had much time to examine it. Initial exploration shows absolutely massive main files (asset.csv is 1.8 GB). These files are too large to open with Excel, but DuckDB has proved an excellent tool in showing some useful features. 

### Figures illustrating exploratory data analysis (EDA) for your project

The following are SQL statements against the DuckDB tables created from the Tolemi csv files. Once DuckDB is installed, creating a table is simple. For example, using the file asset.csv and run from the same directory as the file, the following DuckDB SQL command produces the asset table:

```
CREATE TABLE asset AS
SELECT *
FROM read_csv_auto(
  'asset.csv',
  HEADER = TRUE,
  max_line_size = 100000000
);
```
```
DESCRIBE asset;
```

| column_name             | column_type | null | key  | default | extra |
|--------------------------|--------------|------|------|----------|--------|
| uid                      | VARCHAR      | YES  | NULL | NULL     | NULL   |
| city_id                  | BIGINT       | YES  | NULL | NULL     | NULL   |
| id                       | BIGINT       | YES  | NULL | NULL     | NULL   |
| version                  | BIGINT       | YES  | NULL | NULL     | NULL   |
| asset_type_id            | VARCHAR      | YES  | NULL | NULL     | NULL   |
| date_created             | TIMESTAMP    | YES  | NULL | NULL     | NULL   |
| last_updated             | TIMESTAMP    | YES  | NULL | NULL     | NULL   |
| deactivated_at           | VARCHAR      | YES  | NULL | NULL     | NULL   |
| parent_asset_id          | VARCHAR      | YES  | NULL | NULL     | NULL   |
| gis_city_id              | BIGINT       | YES  | NULL | NULL     | NULL   |
| market_status_id         | VARCHAR      | YES  | NULL | NULL     | NULL   |
| owner_type_id            | VARCHAR      | YES  | NULL | NULL     | NULL   |
| reporting_agency_id      | VARCHAR      | YES  | NULL | NULL     | NULL   |
| public_owner_id          | VARCHAR      | YES  | NULL | NULL     | NULL   |
| lien_type_id             | VARCHAR      | YES  | NULL | NULL     | NULL   |
| managing_agency_id       | VARCHAR      | YES  | NULL | NULL     | NULL   |
| bin_id                   | VARCHAR      | YES  | NULL | NULL     | NULL   |
| restricted_access        | BOOLEAN      | YES  | NULL | NULL     | NULL   |
| historical_status        | VARCHAR      | YES  | NULL | NULL     | NULL   |
| os_description           | VARCHAR      | YES  | NULL | NULL     | NULL   |
| mission_dependent        | VARCHAR      | YES  | NULL | NULL     | NULL   |
| publicity_visible        | VARCHAR      | YES  | NULL | NULL     | NULL   |
| full_hash                | VARCHAR      | YES  | NULL | NULL     | NULL   |
| id_hash                  | VARCHAR      | YES  | NULL | NULL     | NULL   |
| alias                    | VARCHAR      | YES  | NULL | NULL     | NULL   |
| real_property_unique_id  | VARCHAR      | YES  | NULL | NULL     | NULL   |
| pid1                     | VARCHAR      | YES  | NULL | NULL     | NULL   |
| pid2                     | VARCHAR      | YES  | NULL | NULL     | NULL   |
| pid3                     | VARCHAR      | YES  | NULL | NULL     | NULL   |
| other_id                 | VARCHAR      | YES  | NULL | NULL     | NULL   |
| address                  | VARCHAR      | YES  | NULL | NULL     | NULL   |
| street_address           | VARCHAR      | YES  | NULL | NULL     | NULL   |
| match_address            | VARCHAR      | YES  | NULL | NULL     | NULL   |
| zip_code                 | VARCHAR      | YES  | NULL | NULL     | NULL   |
| common_name              | VARCHAR      | YES  | NULL | NULL     | NULL   |
| cover                    | VARCHAR      | YES  | NULL | NULL     | NULL   |
| description              | VARCHAR      | YES  | NULL | NULL     | NULL   |
| marketplace_description  | VARCHAR      | YES  | NULL | NULL     | NULL   |
| tsv                      | VARCHAR      | YES  | NULL | NULL     | NULL   |
| location                 | VARCHAR      | YES  | NULL | NULL     | NULL   |
| location_alt             | VARCHAR      | YES  | NULL | NULL     | NULL   |
| polygon                  | VARCHAR      | YES  | NULL | NULL     | NULL   |
| polygon_alt              | VARCHAR      | YES  | NULL | NULL     | NULL   |

```
SELECT COUNT(*) AS total_rows FROM asset;
```

| total_rows |
|------------|
|   636995   |

```
SELECT DISTINCT zip_code FROM asset;
```

| zip_code |
|-----------|
| 04074     |
| 04210     |
| 04106     |
| NULL      |


### Make parquet files from DuckDB tables in the DuckDB CLI

```
CREATE TABLE asset AS
SELECT *
FROM read_csv_auto(
  'asset.csv',
  HEADER = TRUE,
  max_line_size = 100000000
);

CREATE TABLE brownfield AS
SELECT *
FROM read_csv_auto(
  'brownfield.csv',
  HEADER = TRUE,
  max_line_size = 100000000
);

COPY asset TO 'asset.parquet' (FORMAT PARQUET);
COPY brownfield TO 'brownfield.parquet' (FORMAT PARQUET);
```

### Description of results

The data in asset is complex. It is going to take more time to work through it and understand what we need to extract. Of course, this is just one table--there are over 140 csv files just from Tolemi, though many are reference or supplemental tables. From the user guide on the data:
- The “atomic units” (master listings) in the dataset are Assets, Identities and GIS Features.  
    - Asset and identity information further come in two basic types: events, and attributes. 
    - Attributes have simply a value, a date, and an identity or asset id when that value was applicable. 
    - Events have a date, a unique event id, and potentially several other columns describing various attributes of the event in question.

### Description of any unanticpated challenges or risks to project success

- The dataset from Tolemi is extremely large and complex, with very little guidance for its reconstruction or use. 
- Pulling GeoJSON data from the State of Maine website fails repeatedly and has proved unsuccessful thus far. 
- It is not yet clear whether the client really needs another GIS, given their relationship with Tolemi. Building a full-featured GIS is outside the scope of this class, so we need to work on refining our scope. 

###### Reproducibility in accordance with general guidelines in http://github.com/ds5110/git-intro 

### Map Starting Point
Included here is a starting point for our mapping efforts. Filtering down to the state of Maine, making zoom and pan work, and other features are not yet implemented. 

```js
import * as Plot from "npm:@observablehq/plot";
import {feature, mesh} from "npm:topojson-client";
import * as d3 from "npm:d3";

const us = await FileAttachment("counties-albers-10m.json").json();
```

```js
const counties = feature(us, us.objects.counties);
const stateMesh = us.objects.states
  ? mesh(us, us.objects.states, (a, b) => a !== b)
  : null;
```

```js
const chart = Plot.plot({
  width: 975,
  height: 610,
  projection: "identity",
  marks: [
    Plot.geo(counties, {fill: "#e6e6e6", stroke: "#fff", strokeWidth: 0.5} ),
    stateMesh && Plot.geo(stateMesh, {stroke: "#000", strokeWidth: 0.5})
  ].filter(Boolean)
});
```

```js
display(chart)
```






### Cool Stuff

<a href="https://observablehq.com/framework/markdown#grids">Grids</a>
<div class="grid grid-cols-4">
  <div class="card"><h1>A</h1></div>
  <div class="card"><h1>B</h1></div>
  <div class="card"><h1>C</h1></div>
  <div class="card"><h1>D</h1></div>
</div>

<a href="https://observablehq.com/framework/markdown#cards">Cards</a>
<div class="card" style="max-width: 640px;">
  <h2>It gets hotter during summer</h2>
  <h3>And months have 28–31 days</h3>
  ${Plot.cell(weather.slice(-365), {x: (d) => d.date.getUTCDate(), y: (d) => d.date.getUTCMonth(), fill: "temp_max", tip: true, inset: 0.5}).plot({marginTop: 0, height: 240, padding: 0})}
</div>