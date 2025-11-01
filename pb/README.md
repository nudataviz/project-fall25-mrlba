# mrlba

PB notes

## NEXT STEPS

* use python to merge brownfield data with asset data
  * join on "id" in asset.csv and "swarm_asset_id" in the brownfield CSV
* keep the two ids, address (JSON), location (lon/lat), polygon
* save the output to a single parquet file
* see what kind of performance you can get when filtering by census geography (e.g., county, tract) 
* try plotting the multipolygon
* google "convert multipolygon to geojson in javascript" for a hint

## requirements

* A suitable version of "pyarrow" or "fastparquet" is required for parquet support in pandas
  * from the error message: "Use pip or conda to install"
* I used fastparquet because it's apparently lightweight with fewer dependencies
  * I'll use it only to convert CSV to parquet
```
conda install conda-forge::fastparquet
```

## confidentiality

* data contains PII -- although it's all based on publicly available data, keep it confidential
* data have been purchased so don't sell it or give it away

## source data

* sharepoint site with data
  * https://northeastern-my.sharepoint.com/:f:/r/personal/d_koloski_northeastern_edu/Documents/MRLBA-Tolemi-Roux-Xfer?csf=1&web=1&e=TAfMok
* **asset_acs_supplemental_tables.zip**
  * this has one CSV file -- "asset.csv" -- this has MULTIPOLYGONs for assets
  * "asset.csv" has no column "asset_id" but there is a column called "id" containing an 8-digit integer
  * I'll presume that "id" in "asset.csv" is the "asset_id" mentioned in "mlrba-data.pdf"
* **asset_cejst_additionalchars_demographics_supplemental_tables.zip**
  * this has many CSV files and must be unzipped -- students wanted this file
  * brownfield data: data/me_maine_redevelopment_land_bank_epa_brownfield_sites_86314_base.csv
  * there are 400+ rows
  * one column is "swarm_asset_id" -- that's seems to be the only column of interest
* **asset_acs_supplemental_tables.zip**
  * I got this file -- I haven't use it yet

## data dictionary

* **README_TolemiDataset-ALY6989Sep2025.docx** -- sharepoint file that I printed to "mrlba-data.pdf"
* **assets**
  * "asset_id" in master tables and either
  * “asset_id” or "swarm_asset_id" in many referring tables
* **GIS features** 
  * GIS Features information will be referenced by a “gis_feature_id” or “swarm_gis_feature_id”
  * GIS features have a gis_layer_id which describes what they are. 
  * "GIS features are not associated with assets or with identities, 
  but the name of the GIS feature to which an asset belongs will sometimes be mapped in as an attribute, 
  and will be related to Maine's GIS features (list forthcoming)."
* **Supplemental tables**
  * Supplemental tables will reference the master tables via the appropriate xxxxx_id or swarm_xxxxx_id
* data types of interest (notes from class video)
  * brownfield -- site that has environmental problem of some kind
  * school data -- #1 abandoned buildings in Maine -- schools (lead, asbestos, mold, etc.)
  * parcel outlines -- rural counties are keeping track of things with paper maps
  * assessment data is piece #1 (what's on the property, type of building, assessed value of land, improvements, etc.)
