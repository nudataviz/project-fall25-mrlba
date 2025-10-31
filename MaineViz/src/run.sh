#!/bin/sh
curl -f https://cdn.jsdelivr.net/npm/us-atlas@3/counties-10m.json
curl https://install.duckdb.org | sh
cd data
unzip MRLBA-Tolemi-Roux-Xfer.zip 
cd MRLBA-Tolemi-Roux-Xfer
unzip asset_cejst_additionalchars_demographics_supplemental_tables.zip -d asset_cejst_additionalchars_demographics_supplemental_tables
unzip asset_master_table.zip -d asset_master_table
cd asset_master_table
mv asset.csv ../../asset.csv
cd ..
cd asset_cejst_additionalchars_demographics_supplemental_tables
mv me_maine_redevelopment_land_bank_epa_brownfield_sites_86314_base.csv ../../brownfield.csv
cd ../..
duckdb <<'SQL'
CREATE TABLE asset AS
SELECT * FROM read_csv_auto(
  'asset.csv',
  HEADER = TRUE,
  max_line_size = 100000000
);

DESCRIBE asset;
SELECT COUNT(*) AS total_rows FROM asset;
SELECT DISTINCT zip_code FROM asset;

CREATE TABLE brownfield AS
SELECT * FROM read_csv_auto(
  'brownfield.csv',
  HEADER = TRUE,
  max_line_size = 100000000
);

COPY asset TO 'asset.parquet' (FORMAT PARQUET);
COPY brownfield TO 'brownfield.parquet' (FORMAT PARQUET);
SQL