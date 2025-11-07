# Viz Data Import Prototyping

### Make parquet files from DuckDB tables in the DuckDB CLI
Before this will run, you must execute the following commands in the DuckDB CLI. Be sure to run the CLI from the same folder as your files, or provide relative/absolute paths to the files. Note that 'brownfield.csv' was renamed from 'me_maine_redevelopment_land_bank_epa_brownfield_sites_86314_base.csv'.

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

Once those are created, move them to the /data directory in the src folder of this project (you may need to create the folder, as it's part of the git ignore).

```js
import * as Plot from "npm:@observablehq/plot";
import {feature, mesh} from "npm:topojson-client";
import * as d3 from "npm:d3";
import * as duckdb from "npm:@duckdb/duckdb-wasm";
import {DuckDBClient} from "npm:@observablehq/duckdb";

const db = await DuckDBClient.of({
  asset:             FileAttachment("data/asset.parquet"),
  //identity:          FileAttachment("data/identity.parquet"),
  //asset_identity:    FileAttachment("data/asset_identity.parquet"),
  //gis_feature:       FileAttachment("data/gis_feature.parquet"),
  //gis_layer:         FileAttachment("data/gis_layer.parquet"),
  brownfield:        FileAttachment("data/brownfield.parquet")
});
await db.sql`INSTALL spatial;`;
await db.sql`LOAD spatial;`;

const us = await FileAttachment("counties-10m.json").json();
```

```js
const counties = feature(us, us.objects.counties)
  .features
  .filter(d => d.id.startsWith("23"));

const maine = feature(us, us.objects.states).features.find(d => d.id === "23");
const maineMesh = mesh(us, us.objects.states, (a, b) => a.id === "23" && b.id === "23");
```

```js
const chart = Plot.plot({
  width: 975,
  height: 610,
  projection: {type: "albers", domain: maine},
  marks: [
    Plot.geo(counties, 
        {fill: "#e6e6e6", 
        stroke: "#fff", 
        strokeWidth: 0.5} ),
    maineMesh && Plot.geo(maineMesh, {stroke: "#000", strokeWidth: 0.5}),
    Plot.dot(brownfieldPoints, {x: "lon", y: "lat", r: 3, fill: "crimson", opacity: 0.8, title: d => d.id}),
  ].filter(Boolean)
});
```

```js
display(chart)
```

```js echo
const brownfield_sites_result = await db.sql
    `SELECT
        a.id,
        a.polygon
    FROM asset AS a
    JOIN brownfield AS b
        ON a.id = b.swarm_asset_id`;

const brownfield_sites = brownfield_sites_result.toArray();
display(brownfield_sites);

const brownfieldPoints = brownfield_sites
  .map(d => {
    const wkt = d.polygon;
    if (!wkt) return null;
    const [lon, lat] = centroidFromWKT(wkt);
    return { id: d.id, lon, lat };
  })
  .filter(Boolean);
```


```js
// This block is pure ChatGPT code:

// --- centroid helpers for WKT POLYGON/MULTIPOLYGON ---
// Parses the first ring of a POLYGON/MULTIPOLYGON WKT and returns an array of [lon, lat].
function parseFirstRingFromWKT(wkt) {
  // Normalize and extract the first ring only
  let s = wkt.trim();
  s = s.replace(/^MULTIPOLYGON\s*\(\(\(|^POLYGON\s*\(\(/i, "");
  s = s.split("))")[0];          // up to the end of first polygon
  s = s.split("),(")[0];         // only the first ring
  const coords = s.split(",").map(p =>
    p.trim().split(/\s+/).map(Number) // [lon, lat]
  );
  return coords.map(([lon, lat]) => [lon, lat]);
}

// Centroid of a ring via the polygon (shoelace) formula; falls back to average if area=0.
function ringCentroid(ring) {
  let area = 0, cx = 0, cy = 0;
  for (let i = 0, n = ring.length, j = n - 1; i < n; j = i++) {
    const [x0, y0] = ring[j], [x1, y1] = ring[i];
    const a = x0 * y1 - x1 * y0;
    area += a;
    cx += (x0 + x1) * a;
    cy += (y0 + y1) * a;
  }
  area *= 0.5;
  if (!isFinite(area) || area === 0) {
    // fallback: arithmetic mean
    const n = ring.length;
    return [
      ring.reduce((s, p) => s + p[0], 0) / n,
      ring.reduce((s, p) => s + p[1], 0) / n
    ];
  }
  return [cx / (6 * area), cy / (6 * area)];
}

function centroidFromWKT(wkt) {
  const ring = parseFirstRingFromWKT(wkt);
  return ringCentroid(ring); // [lon, lat]
}

```



```js
// const resultID = await db.sql`SELECT count() AS count FROM identity;`;
// const countID = resultID.toArray()[0].count;

// const result = await db.sql`
//     SELECT gl.id AS layer_id,
//         gl.name AS layer_name,
//         COUNT(*) AS feature_count
//     FROM gis_feature gf
//     JOIN gis_layer   gl
//     ON gf.gis_layer_id = gl.id
//     GROUP BY gl.id, gl.name
//     ORDER BY feature_count DESC, layer_name;
// `;
// const gis = result.toArray();
```

```js
//display(countID);
//display(gis);
```
