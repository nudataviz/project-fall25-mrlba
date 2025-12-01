import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load enriched data
df = pd.read_csv('data/full_enrollment_enriched.csv')

# Data preparation
df['Year Opened'] = pd.to_numeric(df['Year Opened'], errors='coerce')
df['Year Closed Final'] = pd.to_numeric(df['Year Closed Final'], errors='coerce')
df['Total_Enrollment'] = df['k12student_k12studentstudentidentifierstate (DISTINCT_COUNT)']
df['Is_Closed'] = df['closure_confirmed'].notna() & (df['closure_confirmed'] != 'NaN')

# Aggregate to school level
school_summary = df.groupby('School Name').agg({
    'Year Opened': 'first',
    'Year Closed Final': 'first',
    'Is_Closed': 'first',
    'Total_Enrollment': ['min', 'max', 'mean', 'last'],
    'Year': ['min', 'max'],
    'Locale_Code': 'first',
    'County_NCES': 'first',
    'Total_Population': 'first',
    'Latitude': 'first',
    'Longitude': 'first'
}).reset_index()

school_summary.columns = ['School_Name', 'Year_Opened', 'Year_Closed', 'Is_Closed',
                          'Min_Enrollment', 'Max_Enrollment', 'Avg_Enrollment', 
                          'Final_Enrollment', 'First_Year', 'Last_Year',
                          'Locale_Code', 'County', 'Tract_Population',
                          'Latitude', 'Longitude']

# Locale mapping
locale_mapping = {
    11: 'City: Large', 12: 'City: Midsize', 13: 'City: Small',
    21: 'Suburb: Large', 22: 'Suburb: Midsize', 23: 'Suburb: Small',
    31: 'Town: Fringe', 32: 'Town: Distant', 33: 'Town: Remote',
    41: 'Rural: Fringe', 42: 'Rural: Distant', 43: 'Rural: Remote'
}
school_summary['Locale_Type'] = school_summary['Locale_Code'].map(locale_mapping)

# Rural/Urban classification
school_summary['Locale_Category'] = school_summary['Locale_Code'].apply(
    lambda x: 'City' if pd.notna(x) and x < 20 else
              'Suburb' if pd.notna(x) and 20 <= x < 30 else
              'Town' if pd.notna(x) and 30 <= x < 40 else
              'Rural' if pd.notna(x) and x >= 40 else 'Unknown'
)

# Filter valid data
school_summary_valid = school_summary[
    (school_summary['Year_Opened'].notna()) & 
    (school_summary['Final_Enrollment'] > 0) &
    (school_summary['Locale_Type'].notna())
].copy()

print("=" * 100)
print("POPULATION-WEIGHTED SCHOOL CLOSURE ANALYSIS")
print("=" * 100)

# ============================================================================
# 1. ENROLLMENT-WEIGHTED CLOSURE ANALYSIS
# ============================================================================
print("\n" + "=" * 100)
print("1. STUDENT ENROLLMENT IMPACT ANALYSIS")
print("=" * 100)

locale_enrollment = school_summary_valid.groupby(['Locale_Category', 'Is_Closed']).agg({
    'Final_Enrollment': ['sum', 'count', 'mean']
}).reset_index()

locale_enrollment.columns = ['Locale_Category', 'Is_Closed', 'Total_Enrollment', 'Num_Schools', 'Avg_Enrollment']

# Pivot to get open vs closed
locale_pivot = locale_enrollment.pivot(index='Locale_Category', columns='Is_Closed', values=['Total_Enrollment', 'Num_Schools'])
locale_pivot.columns = ['Enrollment_Open', 'Enrollment_Closed', 'Schools_Open', 'Schools_Closed']
locale_pivot = locale_pivot.fillna(0)

locale_pivot['Total_Students'] = locale_pivot['Enrollment_Open'] + locale_pivot['Enrollment_Closed']
locale_pivot['Total_Schools'] = locale_pivot['Schools_Open'] + locale_pivot['Schools_Closed']
locale_pivot['Pct_Students_Lost'] = (locale_pivot['Enrollment_Closed'] / locale_pivot['Total_Students'] * 100).round(1)
locale_pivot['Pct_Schools_Lost'] = (locale_pivot['Schools_Closed'] / locale_pivot['Total_Schools'] * 100).round(1)

print("\nEnrollment-Weighted Analysis by Locale:")
print(locale_pivot[['Schools_Open', 'Schools_Closed', 'Total_Schools', 'Pct_Schools_Lost',
                    'Enrollment_Open', 'Enrollment_Closed', 'Total_Students', 'Pct_Students_Lost']].to_string())

print("\n" + "-" * 100)
print("KEY INSIGHTS:")
print("-" * 100)

for locale in locale_pivot.index:
    students_lost = locale_pivot.loc[locale, 'Enrollment_Closed']
    pct_students = locale_pivot.loc[locale, 'Pct_Students_Lost']
    pct_schools = locale_pivot.loc[locale, 'Pct_Schools_Lost']
    
    print(f"{locale}: {students_lost:.0f} students affected by closures "
          f"({pct_students:.1f}% of {locale.lower()} enrollment, {pct_schools:.1f}% of schools)")

# ============================================================================
# 2. POPULATION-WEIGHTED ANALYSIS
# ============================================================================
print("\n" + "=" * 100)
print("2. POPULATION-WEIGHTED CLOSURE RATES")
print("=" * 100)

pop_data = school_summary_valid[school_summary_valid['Tract_Population'].notna()].copy()

print(f"\nSchools with population data: {len(pop_data)}")

# Calculate population-weighted closure rate
locale_pop = pop_data.groupby(['Locale_Category', 'Is_Closed']).agg({
    'Tract_Population': 'sum',
    'School_Name': 'count'
}).reset_index()

locale_pop.columns = ['Locale_Category', 'Is_Closed', 'Total_Population', 'Num_Schools']

# Pivot
pop_pivot = locale_pop.pivot(index='Locale_Category', columns='Is_Closed', values=['Total_Population', 'Num_Schools'])
pop_pivot.columns = ['Pop_Open', 'Pop_Closed', 'Schools_Open', 'Schools_Closed']
pop_pivot = pop_pivot.fillna(0)

pop_pivot['Total_Population'] = pop_pivot['Pop_Open'] + pop_pivot['Pop_Closed']
pop_pivot['Total_Schools'] = pop_pivot['Schools_Open'] + pop_pivot['Schools_Closed']
pop_pivot['Closures_Per_100K'] = (pop_pivot['Schools_Closed'] / (pop_pivot['Total_Population'] / 100000)).round(2)
pop_pivot['Students_Per_School'] = ((pop_pivot['Pop_Open'] + pop_pivot['Pop_Closed']) / pop_pivot['Total_Schools']).round(0)

print("\nPopulation-Weighted Closure Rates:")
print(pop_pivot[['Total_Population', 'Total_Schools', 'Schools_Closed', 'Closures_Per_100K']].to_string())

print("\n" + "-" * 100)
print("Closures per 100,000 population:")
for locale in pop_pivot.index:
    rate = pop_pivot.loc[locale, 'Closures_Per_100K']
    print(f"  {locale}: {rate:.2f} school closures per 100K residents")

# ============================================================================
# 3. PER-CAPITA SCHOOL AVAILABILITY
# ============================================================================
print("\n" + "=" * 100)
print("3. SCHOOL AVAILABILITY PER CAPITA")
print("=" * 100)

# Current schools per capita (open schools only)
current_availability = pop_data[~pop_data['Is_Closed']].groupby('Locale_Category').agg({
    'Tract_Population': 'sum',
    'School_Name': 'count',
    'Final_Enrollment': 'sum'
}).reset_index()

current_availability.columns = ['Locale_Category', 'Population', 'Num_Schools', 'Total_Enrollment']
current_availability['Schools_Per_100K'] = (current_availability['Num_Schools'] / (current_availability['Population'] / 100000)).round(2)
current_availability['Students_Per_School'] = (current_availability['Total_Enrollment'] / current_availability['Num_Schools']).round(0)
current_availability['Student_Teacher_Density'] = (current_availability['Total_Enrollment'] / current_availability['Population'] * 100).round(2)

print("\nCurrent School Availability (Open Schools Only):")
print(current_availability[['Locale_Category', 'Population', 'Num_Schools', 'Schools_Per_100K', 
                           'Students_Per_School', 'Student_Teacher_Density']].to_string(index=False))

# ============================================================================
# 4. DETAILED LOCALE TYPE ANALYSIS
# ============================================================================
print("\n" + "=" * 100)
print("4. DETAILED LOCALE TYPE BREAKDOWN")
print("=" * 100)

detailed_locale = school_summary_valid.groupby(['Locale_Type', 'Is_Closed']).agg({
    'Final_Enrollment': ['sum', 'count', 'mean']
}).reset_index()

detailed_locale.columns = ['Locale_Type', 'Is_Closed', 'Total_Enrollment', 'Num_Schools', 'Avg_Enrollment']

detailed_pivot = detailed_locale.pivot(index='Locale_Type', columns='Is_Closed', values=['Total_Enrollment', 'Num_Schools'])
detailed_pivot.columns = ['Enrollment_Open', 'Enrollment_Closed', 'Schools_Open', 'Schools_Closed']
detailed_pivot = detailed_pivot.fillna(0)

detailed_pivot['Total_Enrollment'] = detailed_pivot['Enrollment_Open'] + detailed_pivot['Enrollment_Closed']
detailed_pivot['Pct_Students_Lost'] = (detailed_pivot['Enrollment_Closed'] / detailed_pivot['Total_Enrollment'] * 100).round(1)
detailed_pivot['Pct_Schools_Lost'] = (detailed_pivot['Schools_Closed'] / (detailed_pivot['Schools_Open'] + detailed_pivot['Schools_Closed']) * 100).round(1)

detailed_pivot = detailed_pivot.sort_values('Pct_Students_Lost', ascending=False)

print("\nDetailed Locale Type - Student Impact:")
print(detailed_pivot[['Schools_Open', 'Schools_Closed', 'Pct_Schools_Lost',
                      'Enrollment_Open', 'Enrollment_Closed', 'Total_Enrollment', 'Pct_Students_Lost']].to_string())

# ============================================================================
# 5. VISUALIZATIONS
# ============================================================================

fig = plt.figure(figsize=(20, 16))

# Plot 1: Students Lost by Locale
ax1 = plt.subplot(3, 3, 1)
locale_plot = locale_pivot.sort_values('Enrollment_Closed', ascending=False)
ax1.bar(range(len(locale_plot)), locale_plot['Enrollment_Closed'], 
       color='crimson', alpha=0.7, edgecolor='black')
ax1.set_xticks(range(len(locale_plot)))
ax1.set_xticklabels(locale_plot.index, rotation=45, ha='right')
ax1.set_ylabel('Students Affected')
ax1.set_title('Total Students Affected by Closures', fontweight='bold', fontsize=14)
ax1.grid(True, alpha=0.3, axis='y')

# Add values on bars
for i, (idx, row) in enumerate(locale_plot.iterrows()):
    ax1.text(i, row['Enrollment_Closed'] + 100, f"{row['Enrollment_Closed']:.0f}", 
            ha='center', va='bottom', fontweight='bold')

# Plot 2: % of Students Lost
ax2 = plt.subplot(3, 3, 2)
locale_plot2 = locale_pivot.sort_values('Pct_Students_Lost', ascending=False)
colors = ['#e74c3c' if x > 20 else '#f39c12' if x > 10 else '#2ecc71' 
          for x in locale_plot2['Pct_Students_Lost']]
ax2.bar(range(len(locale_plot2)), locale_plot2['Pct_Students_Lost'], 
       color=colors, alpha=0.7, edgecolor='black')
ax2.set_xticks(range(len(locale_plot2)))
ax2.set_xticklabels(locale_plot2.index, rotation=45, ha='right')
ax2.set_ylabel('% of Enrollment Lost')
ax2.set_title('% of Students Affected by Closures', fontweight='bold', fontsize=14)
ax2.grid(True, alpha=0.3, axis='y')

# Add values
for i, (idx, row) in enumerate(locale_plot2.iterrows()):
    ax2.text(i, row['Pct_Students_Lost'] + 0.5, f"{row['Pct_Students_Lost']:.1f}%", 
            ha='center', va='bottom', fontweight='bold')

# Plot 3: Closures per 100K population
ax3 = plt.subplot(3, 3, 3)
pop_plot = pop_pivot.sort_values('Closures_Per_100K', ascending=False)
ax3.bar(range(len(pop_plot)), pop_plot['Closures_Per_100K'], 
       color='#9b59b6', alpha=0.7, edgecolor='black')
ax3.set_xticks(range(len(pop_plot)))
ax3.set_xticklabels(pop_plot.index, rotation=45, ha='right')
ax3.set_ylabel('Closures per 100K Population')
ax3.set_title('Population-Weighted Closure Rate', fontweight='bold', fontsize=14)
ax3.grid(True, alpha=0.3, axis='y')

# Plot 4: School vs Students Lost (comparison)
ax4 = plt.subplot(3, 3, 4)
x = np.arange(len(locale_pivot))
width = 0.35
ax4.bar(x - width/2, locale_pivot['Pct_Schools_Lost'], width, 
       label='% Schools Lost', color='#3498db', alpha=0.7, edgecolor='black')
ax4.bar(x + width/2, locale_pivot['Pct_Students_Lost'], width,
       label='% Students Lost', color='#e74c3c', alpha=0.7, edgecolor='black')
ax4.set_xticks(x)
ax4.set_xticklabels(locale_pivot.index, rotation=45, ha='right')
ax4.set_ylabel('Percentage')
ax4.set_title('Schools Lost vs Students Lost', fontweight='bold', fontsize=14)
ax4.legend()
ax4.grid(True, alpha=0.3, axis='y')

# Plot 5: Current Schools per 100K
ax5 = plt.subplot(3, 3, 5)
ax5.bar(range(len(current_availability)), current_availability['Schools_Per_100K'],
       color='#27ae60', alpha=0.7, edgecolor='black')
ax5.set_xticks(range(len(current_availability)))
ax5.set_xticklabels(current_availability['Locale_Category'], rotation=45, ha='right')
ax5.set_ylabel('Schools per 100K Population')
ax5.set_title('Current School Density (Open Schools)', fontweight='bold', fontsize=14)
ax5.grid(True, alpha=0.3, axis='y')

# Plot 6: Average Students per School
ax6 = plt.subplot(3, 3, 6)
ax6.bar(range(len(current_availability)), current_availability['Students_Per_School'],
       color='#e67e22', alpha=0.7, edgecolor='black')
ax6.set_xticks(range(len(current_availability)))
ax6.set_xticklabels(current_availability['Locale_Category'], rotation=45, ha='right')
ax6.set_ylabel('Students per School')
ax6.set_title('Average School Size by Locale', fontweight='bold', fontsize=14)
ax6.grid(True, alpha=0.3, axis='y')

# Plot 7: Detailed Locale - Students Lost
ax7 = plt.subplot(3, 3, 7)
detailed_plot = detailed_pivot.sort_values('Pct_Students_Lost', ascending=False).head(10)
ax7.barh(range(len(detailed_plot)), detailed_plot['Pct_Students_Lost'],
        color='crimson', alpha=0.7, edgecolor='black')
ax7.set_yticks(range(len(detailed_plot)))
ax7.set_yticklabels(detailed_plot.index, fontsize=10)
ax7.set_xlabel('% of Students Lost to Closures')
ax7.set_title('Top 10 Locale Types by Student Impact', fontweight='bold', fontsize=14)
ax7.grid(True, alpha=0.3, axis='x')

# Plot 8: Total Enrollment by Locale
ax8 = plt.subplot(3, 3, 8)
enrollment_by_locale = locale_pivot.sort_values('Total_Students', ascending=False)
ax8.bar(range(len(enrollment_by_locale)), enrollment_by_locale['Total_Students'],
       color='steelblue', alpha=0.7, edgecolor='black')
ax8.set_xticks(range(len(enrollment_by_locale)))
ax8.set_xticklabels(enrollment_by_locale.index, rotation=45, ha='right')
ax8.set_ylabel('Total Students Served')
ax8.set_title('Total Student Population by Locale', fontweight='bold', fontsize=14)
ax8.grid(True, alpha=0.3, axis='y')

# Plot 9: Stacked bar - Open vs Closed Enrollment
ax9 = plt.subplot(3, 3, 9)
enrollment_stack = locale_pivot.sort_values('Total_Students', ascending=False)
ax9.bar(range(len(enrollment_stack)), enrollment_stack['Enrollment_Open'],
       label='Open Schools', color='steelblue', alpha=0.7, edgecolor='black')
ax9.bar(range(len(enrollment_stack)), enrollment_stack['Enrollment_Closed'],
       bottom=enrollment_stack['Enrollment_Open'],
       label='Closed Schools', color='crimson', alpha=0.7, edgecolor='black')
ax9.set_xticks(range(len(enrollment_stack)))
ax9.set_xticklabels(enrollment_stack.index, rotation=45, ha='right')
ax9.set_ylabel('Total Enrollment')
ax9.set_title('Enrollment: Open vs Closed Schools', fontweight='bold', fontsize=14)
ax9.legend()
ax9.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('population_weighted_analysis.png', dpi=300, bbox_inches='tight')
print("\n" + "=" * 100)
print("Analysis complete! Saved to 'population_weighted_analysis.png'")
print("=" * 100)

# ============================================================================
# SUMMARY STATISTICS
# ============================================================================
print("\n" + "=" * 100)
print("SUMMARY: POPULATION-WEIGHTED FINDINGS")
print("=" * 100)

print("\n1. ABSOLUTE STUDENT IMPACT:")
for locale in locale_pivot.sort_values('Enrollment_Closed', ascending=False).index:
    students = locale_pivot.loc[locale, 'Enrollment_Closed']
    pct = locale_pivot.loc[locale, 'Pct_Students_Lost']
    print(f"   {locale}: {students:.0f} students lost ({pct:.1f}% of {locale.lower()} enrollment)")

print("\n2. PER-CAPITA CLOSURE RATES:")
for locale in pop_pivot.sort_values('Closures_Per_100K', ascending=False).index:
    rate = pop_pivot.loc[locale, 'Closures_Per_100K']
    print(f"   {locale}: {rate:.2f} closures per 100,000 residents")

print("\n3. CURRENT SCHOOL DENSITY:")
for idx, row in current_availability.iterrows():
    print(f"   {row['Locale_Category']}: {row['Schools_Per_100K']:.2f} schools per 100K population "
          f"(avg {row['Students_Per_School']:.0f} students/school)")

print("\n" + "=" * 100)