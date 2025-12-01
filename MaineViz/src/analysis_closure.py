import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Load data
df = pd.read_csv('data/full_enrollment_with_closure.csv')

# ============================================================================
# DATA PREPARATION
# ============================================================================

print("=" * 80)
print("DATA PREPARATION")
print("=" * 80)

# Convert to numeric, handle missing values
df['Year Opened'] = pd.to_numeric(df['Year Opened'], errors='coerce')
df['Year Closed Final'] = pd.to_numeric(df['Year Closed Final'], errors='coerce')
df['Econ_Disadvantaged'] = pd.to_numeric(df['Econ_Disadvantaged'], errors='coerce')
df['Not_Econ_Disadvantaged'] = pd.to_numeric(df['Not_Econ_Disadvantaged'], errors='coerce')
df['Total_Enrollment'] = df['k12student_k12studentstudentidentifierstate (DISTINCT_COUNT)']

# Calculate % economically disadvantaged
df['Pct_Econ_Disadvantaged'] = (df['Econ_Disadvantaged'] / df['Total_Enrollment'] * 100)

# Determine closure status
df['Is_Closed'] = df['closure_confirmed'].notna() & (df['closure_confirmed'] != 'NaN')

# For each school, get summary stats
school_summary = df.groupby('School Name').agg({
    'Year Opened': 'first',
    'Year Closed Final': 'first',
    'Is_Closed': 'first',
    'Total_Enrollment': ['min', 'max', 'mean', 'last'],
    'Pct_Econ_Disadvantaged': 'mean',
    'Year': ['min', 'max']
}).reset_index()

school_summary.columns = ['School_Name', 'Year_Opened', 'Year_Closed', 'Is_Closed',
                          'Min_Enrollment', 'Max_Enrollment', 'Avg_Enrollment', 
                          'Final_Enrollment', 'Avg_Pct_Disadvantaged', 
                          'First_Year', 'Last_Year']

# Calculate age metrics
school_summary['Current_Age'] = 2025 - school_summary['Year_Opened']
school_summary['Age_at_Closure'] = school_summary['Year_Closed'] - school_summary['Year_Opened']

# Calculate enrollment change
school_summary['Enrollment_Change'] = school_summary['Final_Enrollment'] - school_summary['Max_Enrollment']
school_summary['Enrollment_Change_Pct'] = (school_summary['Enrollment_Change'] / school_summary['Max_Enrollment'] * 100)
school_summary['Years_Tracked'] = school_summary['Last_Year'] - school_summary['First_Year']

# Filter: only schools with valid opening dates
school_summary_valid = school_summary[school_summary['Year_Opened'].notna()].copy()

# Split into closed and open
closed_schools = school_summary_valid[school_summary_valid['Is_Closed'] == True].copy()
open_schools = school_summary_valid[school_summary_valid['Is_Closed'] == False].copy()

print(f"\nTotal schools with valid data: {len(school_summary_valid)}")
print(f"Closed schools: {len(closed_schools)}")
print(f"Open schools: {len(open_schools)}")

# ============================================================================
# HYPOTHESIS 1: ENROLLMENT THRESHOLD
# ============================================================================

print("\n" + "=" * 80)
print("HYPOTHESIS 1: Enrollment Threshold Analysis")
print("=" * 80)

print("\nClosed Schools - Final Enrollment Statistics:")
print(closed_schools['Final_Enrollment'].describe())

print("\nOpen Schools - Current Enrollment Statistics:")
print(open_schools['Final_Enrollment'].describe())

# Test enrollment threshold
enrollment_threshold = 150
closed_below_threshold = (closed_schools['Final_Enrollment'] < enrollment_threshold).sum()
print(f"\nClosed schools with final enrollment < {enrollment_threshold}: {closed_below_threshold}/{len(closed_schools)} ({closed_below_threshold/len(closed_schools)*100:.1f}%)")

open_below_threshold = (open_schools['Final_Enrollment'] < enrollment_threshold).sum()
print(f"Open schools with current enrollment < {enrollment_threshold}: {open_below_threshold}/{len(open_schools)} ({open_below_threshold/len(open_schools)*100:.1f}%)")

# ============================================================================
# HYPOTHESIS 2: AGE DISTRIBUTION AT CLOSURE
# ============================================================================

print("\n" + "=" * 80)
print("HYPOTHESIS 2: Age at Closure (Testing Obsolescence Theory)")
print("=" * 80)

print("\nClosed Schools - Age at Closure Statistics:")
print(closed_schools['Age_at_Closure'].describe())

# Test lifecycle stages
age_bins = [0, 40, 60, 80, 150]
age_labels = ['<40 years', '40-59 years', '60-79 years', '80+ years']
closed_schools['Age_Category'] = pd.cut(closed_schools['Age_at_Closure'], bins=age_bins, labels=age_labels)

print("\nDistribution of closures by age category:")
print(closed_schools['Age_Category'].value_counts().sort_index())

# ============================================================================
# HYPOTHESIS 3: AGE × ENROLLMENT INTERACTION
# ============================================================================

print("\n" + "=" * 80)
print("HYPOTHESIS 3: Age × Enrollment Interaction")
print("=" * 80)

# Create contingency table
enrollment_bins = [0, 150, 250, 1000]
enrollment_labels = ['<150', '150-250', '>250']

closed_schools['Enrollment_Category'] = pd.cut(closed_schools['Final_Enrollment'], 
                                                bins=enrollment_bins, labels=enrollment_labels)
open_schools['Enrollment_Category'] = pd.cut(open_schools['Final_Enrollment'], 
                                              bins=enrollment_bins, labels=enrollment_labels)

# For closed schools
print("\nClosed Schools - Age × Enrollment Cross-tabulation:")
closed_crosstab = pd.crosstab(closed_schools['Age_Category'], 
                               closed_schools['Enrollment_Category'], 
                               margins=True)
print(closed_crosstab)

# ============================================================================
# HYPOTHESIS 4: ECONOMIC DISADVANTAGE
# ============================================================================

print("\n" + "=" * 80)
print("HYPOTHESIS 4: Economic Disadvantage Analysis")
print("=" * 80)

print("\nAverage % Economically Disadvantaged:")
print(f"Closed schools: {closed_schools['Avg_Pct_Disadvantaged'].mean():.1f}%")
print(f"Open schools: {open_schools['Avg_Pct_Disadvantaged'].mean():.1f}%")

# Statistical test
t_stat, p_value = stats.ttest_ind(closed_schools['Avg_Pct_Disadvantaged'].dropna(),
                                    open_schools['Avg_Pct_Disadvantaged'].dropna())
print(f"\nT-test: t={t_stat:.3f}, p={p_value:.4f}")
if p_value < 0.05:
    print("Significant difference in economic disadvantage between closed and open schools!")

# ============================================================================
# VISUALIZATIONS
# ============================================================================

fig = plt.figure(figsize=(20, 24))

# ---- Plot 1: Enrollment vs Age Scatter ----
ax1 = plt.subplot(4, 3, 1)
ax1.scatter(open_schools['Current_Age'], open_schools['Final_Enrollment'], 
           alpha=0.6, s=50, label='Open', color='steelblue')
ax1.scatter(closed_schools['Age_at_Closure'], closed_schools['Final_Enrollment'], 
           alpha=0.6, s=50, label='Closed', color='crimson')
ax1.axhline(y=150, color='orange', linestyle='--', linewidth=2, label='Threshold (150)')
ax1.axvline(x=60, color='purple', linestyle='--', linewidth=2, label='Age 60')
ax1.set_xlabel('Building Age (years)')
ax1.set_ylabel('Enrollment')
ax1.set_title('Enrollment vs. Building Age\n(Closed vs. Open Schools)')
ax1.legend()
ax1.grid(True, alpha=0.3)

# ---- Plot 2: Final Enrollment Distribution ----
ax2 = plt.subplot(4, 3, 2)
bins = range(0, 1000, 50)
ax2.hist(closed_schools['Final_Enrollment'], bins=bins, alpha=0.6, 
        label='Closed', color='crimson', edgecolor='black')
ax2.hist(open_schools['Final_Enrollment'], bins=bins, alpha=0.6, 
        label='Open', color='steelblue', edgecolor='black')
ax2.axvline(x=150, color='orange', linestyle='--', linewidth=2)
ax2.set_xlabel('Final Enrollment')
ax2.set_ylabel('Number of Schools')
ax2.set_title('Distribution of Final/Current Enrollment')
ax2.legend()

# ---- Plot 3: Age Distribution at Closure ----
ax3 = plt.subplot(4, 3, 3)
bins = range(0, 150, 10)
ax3.hist(closed_schools['Age_at_Closure'], bins=bins, alpha=0.7, 
        color='crimson', edgecolor='black')
ax3.axvline(x=60, color='purple', linestyle='--', linewidth=2, label='Age 60')
ax3.axvline(x=closed_schools['Age_at_Closure'].median(), color='gold', 
           linestyle='-', linewidth=2, label=f"Median ({closed_schools['Age_at_Closure'].median():.0f})")
ax3.set_xlabel('Age at Closure (years)')
ax3.set_ylabel('Number of Schools')
ax3.set_title('Age Distribution of Closed Schools')
ax3.legend()

# ---- Plot 4: Age Category Stacked by Enrollment ----
ax4 = plt.subplot(4, 3, 4)
age_enroll_crosstab = pd.crosstab(closed_schools['Age_Category'], 
                                   closed_schools['Enrollment_Category'])
age_enroll_crosstab.plot(kind='bar', stacked=True, ax=ax4, 
                         color=['#e74c3c', '#f39c12', '#2ecc71'])
ax4.set_xlabel('Age Category')
ax4.set_ylabel('Number of Closed Schools')
ax4.set_title('Closed Schools: Age Category by Enrollment Size')
ax4.legend(title='Enrollment')
plt.setp(ax4.xaxis.get_majorticklabels(), rotation=45)

# ---- Plot 5: Economic Disadvantage Box Plot ----
ax5 = plt.subplot(4, 3, 5)
data_to_plot = [closed_schools['Avg_Pct_Disadvantaged'].dropna(), 
                open_schools['Avg_Pct_Disadvantaged'].dropna()]
bp = ax5.boxplot(data_to_plot, labels=['Closed', 'Open'], patch_artist=True)
bp['boxes'][0].set_facecolor('crimson')
bp['boxes'][1].set_facecolor('steelblue')
ax5.set_ylabel('% Economically Disadvantaged')
ax5.set_title('Economic Disadvantage: Closed vs. Open Schools')
ax5.grid(True, alpha=0.3, axis='y')

# ---- Plot 6: Enrollment Change ----
ax6 = plt.subplot(4, 3, 6)
ax6.scatter(closed_schools['Max_Enrollment'], closed_schools['Enrollment_Change_Pct'], 
           alpha=0.6, s=50, color='crimson', label='Closed')
ax6.scatter(open_schools['Max_Enrollment'], open_schools['Enrollment_Change_Pct'], 
           alpha=0.6, s=50, color='steelblue', label='Open')
ax6.axhline(y=0, color='black', linestyle='-', linewidth=1)
ax6.axhline(y=-20, color='orange', linestyle='--', linewidth=2, label='-20% Threshold')
ax6.set_xlabel('Peak Enrollment')
ax6.set_ylabel('Enrollment Change (%)')
ax6.set_title('Enrollment Change from Peak')
ax6.legend()
ax6.grid(True, alpha=0.3)

# ---- Plot 7: Risk Quadrants (Age × Enrollment) ----
ax7 = plt.subplot(4, 3, 7)
ax7.scatter(open_schools['Current_Age'], open_schools['Final_Enrollment'], 
           alpha=0.6, s=80, label='Open', color='steelblue', marker='o')
ax7.scatter(closed_schools['Age_at_Closure'], closed_schools['Final_Enrollment'], 
           alpha=0.6, s=80, label='Closed', color='crimson', marker='X')
ax7.axhline(y=150, color='orange', linestyle='--', linewidth=2, alpha=0.7)
ax7.axvline(x=60, color='purple', linestyle='--', linewidth=2, alpha=0.7)
ax7.text(70, 400, 'Old Building\nHigh Enrollment', fontsize=10, alpha=0.5)
ax7.text(70, 50, 'Old Building\nLow Enrollment\n(HIGH RISK)', fontsize=10, 
        alpha=0.7, color='red', weight='bold')
ax7.text(20, 400, 'New Building\nHigh Enrollment', fontsize=10, alpha=0.5)
ax7.text(20, 50, 'New Building\nLow Enrollment', fontsize=10, alpha=0.5)
ax7.set_xlabel('Building Age (years)')
ax7.set_ylabel('Enrollment')
ax7.set_title('Risk Quadrants: Age × Enrollment')
ax7.legend()
ax7.grid(True, alpha=0.3)

# ---- Plot 8: Closure Rate Heatmap ----
ax8 = plt.subplot(4, 3, 8)
# Combine open and closed for closure rate calculation
all_schools = pd.concat([open_schools, closed_schools])
all_schools['Age_Category'] = pd.cut(all_schools['Current_Age'].fillna(all_schools['Age_at_Closure']), 
                                     bins=age_bins, labels=age_labels)
all_schools['Enrollment_Category'] = pd.cut(all_schools['Final_Enrollment'], 
                                            bins=enrollment_bins, labels=enrollment_labels)
# Calculate closure rates
heatmap_totals = pd.crosstab(all_schools['Age_Category'], all_schools['Enrollment_Category']).fillna(1)
heatmap_closed = pd.crosstab(all_schools[all_schools['Is_Closed']]['Age_Category'], 
                             all_schools[all_schools['Is_Closed']]['Enrollment_Category']).fillna(0)
# Reindex to match dimensions
heatmap_closed = heatmap_closed.reindex(index=heatmap_totals.index, columns=heatmap_totals.columns, fill_value=0)
closure_rate = (heatmap_closed / heatmap_totals * 100).fillna(0)
sns.heatmap(closure_rate, annot=True, fmt='.0f', cmap='YlOrRd', ax=ax8, 
           cbar_kws={'label': 'Closure Rate (%)'}, vmin=0, vmax=100)
ax8.set_title('Closure Rate (%) by Age × Enrollment')
ax8.set_ylabel('Age Category')
ax8.set_xlabel('Enrollment Category')

# ---- Plot 9: Years to Closure from Peak ----
ax9 = plt.subplot(4, 3, 9)
closed_schools['Years_Peak_to_Closure'] = closed_schools['Last_Year'] - closed_schools['First_Year']
ax9.hist(closed_schools['Years_Peak_to_Closure'].dropna(), bins=range(0, 12), 
        alpha=0.7, color='crimson', edgecolor='black')
ax9.set_xlabel('Years from First Report to Closure')
ax9.set_ylabel('Number of Schools')
ax9.set_title('Time from First Report to Closure')
median_years = closed_schools['Years_Peak_to_Closure'].median()
ax9.axvline(x=median_years, color='gold', linestyle='--', linewidth=2, 
           label=f'Median ({median_years:.0f} years)')
ax9.legend()

# ---- Plot 10: Enrollment Trajectories (Sample) ----
ax10 = plt.subplot(4, 3, 10)
# Plot trajectories for 10 randomly sampled closed schools
sample_closed = closed_schools.sample(min(10, len(closed_schools)))
for school in sample_closed['School_Name']:
    school_data = df[df['School Name'] == school].sort_values('Year')
    ax10.plot(school_data['Year'], school_data['Total_Enrollment'], 
             alpha=0.6, marker='o', markersize=4)
ax10.set_xlabel('Year')
ax10.set_ylabel('Enrollment')
ax10.set_title(f'Enrollment Trajectories\n({len(sample_closed)} Closed Schools)')
ax10.grid(True, alpha=0.3)

# ---- Plot 11: Economic Disadvantage Over Time ----
ax11 = plt.subplot(4, 3, 11)
sample_closed = closed_schools.sample(min(10, len(closed_schools)))
for school in sample_closed['School_Name']:
    school_data = df[df['School Name'] == school].sort_values('Year')
    ax11.plot(school_data['Year'], school_data['Pct_Econ_Disadvantaged'], 
             alpha=0.6, marker='o', markersize=4)
ax11.set_xlabel('Year')
ax11.set_ylabel('% Economically Disadvantaged')
ax11.set_title(f'Economic Disadvantage Trend\n({len(sample_closed)} Closed Schools)')
ax11.grid(True, alpha=0.3)

# ---- Plot 12: Avg Enrollment by Age Bins ----
ax12 = plt.subplot(4, 3, 12)
age_enrollment_avg = all_schools.groupby('Age_Category')['Final_Enrollment'].mean()
colors = ['steelblue' if i < 2 else 'orange' if i < 3 else 'crimson' 
          for i in range(len(age_enrollment_avg))]
age_enrollment_avg.plot(kind='bar', ax=ax12, color=colors, edgecolor='black')
ax12.set_ylabel('Average Enrollment')
ax12.set_xlabel('Age Category')
ax12.set_title('Average Enrollment by Building Age')
plt.setp(ax12.xaxis.get_majorticklabels(), rotation=45)
ax12.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('school_closure_analysis.png', dpi=300, bbox_inches='tight')
print("\n" + "=" * 80)
print("Analysis complete! Saved visualization to 'school_closure_analysis.png'")
print("=" * 80)
plt.show()

# ============================================================================
# EXPORT SUMMARY STATISTICS
# ============================================================================

summary_stats = pd.DataFrame({
    'Metric': [
        'Total Schools (with valid data)',
        'Closed Schools',
        'Open Schools',
        'Median Age at Closure (years)',
        'Median Final Enrollment (Closed)',
        'Median Current Enrollment (Open)',
        'Closed Schools with Enrollment < 150',
        'Open Schools with Enrollment < 150',
        'Avg % Econ Disadvantaged (Closed)',
        'Avg % Econ Disadvantaged (Open)',
        'Closures Age < 40',
        'Closures Age 40-59',
        'Closures Age 60-79',
        'Closures Age 80+'
    ],
    'Value': [
        len(school_summary_valid),
        len(closed_schools),
        len(open_schools),
        f"{closed_schools['Age_at_Closure'].median():.0f}",
        f"{closed_schools['Final_Enrollment'].median():.0f}",
        f"{open_schools['Final_Enrollment'].median():.0f}",
        f"{closed_below_threshold} ({closed_below_threshold/len(closed_schools)*100:.1f}%)",
        f"{open_below_threshold} ({open_below_threshold/len(open_schools)*100:.1f}%)",
        f"{closed_schools['Avg_Pct_Disadvantaged'].mean():.1f}%",
        f"{open_schools['Avg_Pct_Disadvantaged'].mean():.1f}%",
        closed_schools['Age_Category'].value_counts().get('<40 years', 0),
        closed_schools['Age_Category'].value_counts().get('40-59 years', 0),
        closed_schools['Age_Category'].value_counts().get('60-79 years', 0),
        closed_schools['Age_Category'].value_counts().get('80+ years', 0)
    ]
})

summary_stats.to_csv('closure_analysis_summary.csv', index=False)
print("\nSummary statistics saved to 'closure_analysis_summary.csv'")