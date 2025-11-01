import pandas as pd

# brownfield data came from "data/asset_cejst_additionalchars_demographics_supplemental_tables.zip"
infile = "data/me_maine_redevelopment_land_bank_epa_brownfield_sites_86314_base.csv"
outfile = "data/brownfield.parquet"

# asset data
# infile = "data/asset_master_table.zip" # contains a single file "asset.csv"
# outfile = "data/asset.parquet"

print('reading', infile)
df = pd.read_csv(infile)

print('writing', outfile)
df.to_parquet(outfile)
