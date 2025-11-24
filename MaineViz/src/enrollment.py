import pandas as pd

df = pd.read_csv('data/student_counts_all.csv')
closure = pd.read_csv('data/closure.csv')
econ = pd.read_csv('data/enrollment_economically_disadvantaged.csv')

closure = closure.sort_values('Year Opened').groupby('School Name').first().reset_index()

econ_pivot = econ.pivot_table(index=['School Name', 'School Year'], 
                               columns='Economically Disadvantaged Status', 
                               values='Suppressed Student Counts SY/School Partition (CUSTOM)', 
                               aggfunc='first').reset_index()
econ_pivot.columns = ['School Name', 'School Year', 'Not_Econ_Disadvantaged', 'Econ_Disadvantaged']
econ_pivot['Not_Econ_Disadvantaged'] = pd.to_numeric(econ_pivot['Not_Econ_Disadvantaged'], errors='coerce')
econ_pivot['Econ_Disadvantaged'] = pd.to_numeric(econ_pivot['Econ_Disadvantaged'], errors='coerce')

df = df.merge(econ_pivot, on=['School Name', 'School Year'], how='left')

df = df.merge(closure[['School Name', 'Year Opened', 'Year Closed', 'Location', 'Public Flag', 
                        'School Type', 'Mailing Address', 'Grade Low', 'Grade High']], 
              on='School Name', how='left')

df['Year'] = df['School Year'].str.split('-').str[0].astype(int) + 2000
df.loc[df['Year'] > 2050, 'Year'] -= 100

last_year = df.groupby('School Name')['Year'].max().reset_index()
last_year.columns = ['School Name', 'Last_Report_Year']
df = df.merge(last_year, on='School Name')

has_2024 = df[df['School Year'] == '2024-25']['School Name'].unique()

df['Year Closed Final'] = df['Year Closed']
df['closure_confirmed'] = 'NaN'

for school in df['School Name'].unique():
    school_data = df[df['School Name'] == school].iloc[0]
    last_report = school_data['Last_Report_Year']
    closed_year = school_data['Year Closed']
    
    if school in has_2024:
        if pd.isna(closed_year):
            df.loc[df['School Name'] == school, 'closure_confirmed'] = 'NaN'
    else:
        if pd.notna(closed_year):
            if last_report > closed_year:
                df.loc[df['School Name'] == school, 'Year Closed Final'] = last_report
                df.loc[df['School Name'] == school, 'closure_confirmed'] = 'no'
            else:
                df.loc[df['School Name'] == school, 'closure_confirmed'] = 'yes'
        else:
            df.loc[df['School Name'] == school, 'Year Closed Final'] = last_report
            df.loc[df['School Name'] == school, 'closure_confirmed'] = 'no'

df['estimated_age_closure'] = df['Year Closed Final'] - df['Year Opened']

df.to_csv('data/full_enrollment_with_closure.csv', index=False)

result = df.groupby('School Name').agg({
    'Year Opened': 'first',
    'Year Closed': 'first',
    'Year Closed Final': 'first',
    'closure_confirmed': 'first',
    'estimated_age_closure': 'first',
    'Location': 'first',
    'Public Flag': 'first',
    'School Type': 'first',
    'Mailing Address': 'first',
    'Grade Low': 'first',
    'Grade High': 'first',
    'Last_Report_Year': 'first',
    'Econ_Disadvantaged': 'mean',
    'Not_Econ_Disadvantaged': 'mean'
}).reset_index()

result.to_csv('data/all_schools_with_closure.csv', index=False)

closed_schools = result[result['Year Closed Final'].notna()]
closed_schools.to_csv('data/closed_schools_only.csv', index=False)

print(f"Full time-series: data/full_enrollment_with_closure.csv ({len(df)} rows)")
print(f"All schools summary: data/all_schools_with_closure.csv ({len(result)} schools)")
print(f"Closed schools: data/closed_schools_only.csv ({len(closed_schools)} schools)")