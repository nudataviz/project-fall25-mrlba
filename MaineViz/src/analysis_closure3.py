import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Load data
df = pd.read_csv('data/full_enrollment_with_closure.csv')

# Data preparation
df['Year Opened'] = pd.to_numeric(df['Year Opened'], errors='coerce')
df['Year Closed Final'] = pd.to_numeric(df['Year Closed Final'], errors='coerce')
df['Total_Enrollment'] = df['k12student_k12studentstudentidentifierstate (DISTINCT_COUNT)']
df['Is_Closed'] = df['closure_confirmed'].notna() & (df['closure_confirmed'] != 'NaN')

school_summary = df.groupby('School Name').agg({
    'Year Opened': 'first',
    'Year Closed Final': 'first',
    'Is_Closed': 'first',
    'Total_Enrollment': ['max', 'last']
}).reset_index()

school_summary.columns = ['School_Name', 'Year_Opened', 'Year_Closed', 'Is_Closed',
                          'Max_Enrollment', 'Final_Enrollment']

school_summary['Current_Age'] = 2025 - school_summary['Year_Opened']
school_summary['Age_at_Closure'] = school_summary['Year_Closed'] - school_summary['Year_Opened']

# Use age at closure for closed schools, current age for open schools
school_summary['Age'] = school_summary.apply(
    lambda row: row['Age_at_Closure'] if row['Is_Closed'] else row['Current_Age'], axis=1
)

# Filter valid data (reasonable ages)
school_summary_valid = school_summary[
    (school_summary['Year_Opened'].notna()) & 
    (school_summary['Age'] > 0) & 
    (school_summary['Age'] < 200)
].copy()

print("=" * 100)
print("SCHOOL SURVIVAL ANALYSIS")
print("=" * 100)

# ============================================================================
# 1. SURVIVAL RATE BY AGE
# ============================================================================
print("\n" + "=" * 100)
print("1. SURVIVAL RATE BY AGE")
print("=" * 100)

# Create age bins
age_bins = list(range(0, 151, 10))
school_summary_valid['Age_Bin'] = pd.cut(school_summary_valid['Age'], bins=age_bins)

# Calculate survival rate for each age bin
survival_by_age = school_summary_valid.groupby('Age_Bin').agg({
    'Is_Closed': ['sum', 'count', lambda x: 1 - x.mean()]  # survival rate = 1 - closure rate
}).reset_index()

survival_by_age.columns = ['Age_Bin', 'Closed', 'Total', 'Survival_Rate']
survival_by_age['Age_Midpoint'] = survival_by_age['Age_Bin'].apply(lambda x: x.mid if pd.notna(x) else np.nan)
survival_by_age['Age_Midpoint'] = pd.to_numeric(survival_by_age['Age_Midpoint'], errors='coerce')
survival_by_age['Survival_Rate_Pct'] = survival_by_age['Survival_Rate'] * 100

print("\nSurvival Rate by Age Decade:")
print(survival_by_age[['Age_Bin', 'Closed', 'Total', 'Survival_Rate_Pct']].to_string(index=False))

# Find median survival age (age where 50% have closed)
cumulative_data = []
for age in range(0, 151):
    subset = school_summary_valid[school_summary_valid['Age'] <= age]
    if len(subset) > 0:
        survival_rate = 1 - subset['Is_Closed'].mean()
        cumulative_data.append({'Age': age, 'Survival_Rate': survival_rate})

cumulative_df = pd.DataFrame(cumulative_data)

# Find age where survival drops below 50%
median_survival_age = cumulative_df[cumulative_df['Survival_Rate'] < 0.5]['Age'].min()

if pd.isna(median_survival_age):
    print(f"\n>>> MEDIAN SURVIVAL AGE: Not reached (>50% of schools survive at max observed age)")
    print(f"    At age 150: {cumulative_df[cumulative_df['Age']==150]['Survival_Rate'].values[0]*100:.1f}% still operating")
else:
    print(f"\n>>> MEDIAN SURVIVAL AGE: {median_survival_age:.0f} years")
    print(f"    (50% of schools are still operating at this age)")

# Current survival statistics
current_oldest = school_summary_valid['Age'].max()
survival_at_oldest = 1 - school_summary_valid[school_summary_valid['Age'] >= current_oldest-10]['Is_Closed'].mean()
print(f"\nAt age {current_oldest:.0f} (oldest observed): {survival_at_oldest*100:.1f}% survival rate")

# Key age milestones
milestones = [40, 60, 80, 100, 120]
print("\n" + "-" * 80)
print("Survival Rate at Key Age Milestones:")
print("-" * 80)
for age in milestones:
    subset = school_summary_valid[school_summary_valid['Age'] >= age]
    if len(subset) > 0:
        n_total = len(subset)
        n_closed = subset['Is_Closed'].sum()
        survival = (1 - subset['Is_Closed'].mean()) * 100
        print(f"Age {age:>3}+: {n_total:>3} schools, {n_closed:>3} closed, {survival:>5.1f}% survival rate")

# ============================================================================
# 2. HAZARD RATE (Conditional Closure Risk)
# ============================================================================
print("\n" + "=" * 100)
print("2. HAZARD RATE - Conditional Closure Risk by Age")
print("=" * 100)

# Calculate hazard rate: P(close at age X | survived to age X)
hazard_data = []
for age in range(10, 131, 10):
    # Schools that made it to this age
    at_risk = school_summary_valid[school_summary_valid['Age'] >= age]
    
    # Of those, how many closed in this decade?
    closed_in_decade = at_risk[
        (at_risk['Is_Closed']) & 
        (at_risk['Age_at_Closure'] >= age) & 
        (at_risk['Age_at_Closure'] < age + 10)
    ]
    
    if len(at_risk) > 0:
        hazard_rate = len(closed_in_decade) / len(at_risk) * 100
        hazard_data.append({
            'Age_Range': f"{age}-{age+9}",
            'At_Risk': len(at_risk),
            'Closed': len(closed_in_decade),
            'Hazard_Rate_Pct': hazard_rate
        })

hazard_df = pd.DataFrame(hazard_data)
print("\nHazard Rate by Age Range:")
print(hazard_df.to_string(index=False))

peak_hazard = hazard_df.loc[hazard_df['Hazard_Rate_Pct'].idxmax()]
print(f"\n>>> PEAK HAZARD PERIOD: Age {peak_hazard['Age_Range']}")
print(f"    {peak_hazard['Hazard_Rate_Pct']:.1f}% of schools surviving to this age close during this decade")

# ============================================================================
# 3. SURVIVAL BY ENROLLMENT SIZE
# ============================================================================
print("\n" + "=" * 100)
print("3. SURVIVAL STRATIFIED BY ENROLLMENT SIZE")
print("=" * 100)

# Categorize by enrollment
enrollment_categories = [
    ('Very Small (<100)', school_summary_valid['Final_Enrollment'] < 100),
    ('Small (100-200)', (school_summary_valid['Final_Enrollment'] >= 100) & (school_summary_valid['Final_Enrollment'] < 200)),
    ('Medium (200-400)', (school_summary_valid['Final_Enrollment'] >= 200) & (school_summary_valid['Final_Enrollment'] < 400)),
    ('Large (400+)', school_summary_valid['Final_Enrollment'] >= 400)
]

print("\nSurvival Statistics by Enrollment Category:")
print("-" * 80)
print(f"{'Category':<25} {'Total':>8} {'Closed':>8} {'Survival Rate':>15} {'Avg Age':>10}")
print("-" * 80)

enrollment_survival_curves = {}

for name, condition in enrollment_categories:
    subset = school_summary_valid[condition]
    if len(subset) > 0:
        total = len(subset)
        closed = subset['Is_Closed'].sum()
        survival_rate = (1 - subset['Is_Closed'].mean()) * 100
        avg_age = subset['Age'].mean()
        print(f"{name:<25} {total:>8} {closed:>8} {survival_rate:>14.1f}% {avg_age:>10.1f}")
        
        # Create survival curve for this group
        survival_curve = []
        for age in range(0, 151, 5):
            subset_at_age = subset[subset['Age'] <= age]
            if len(subset_at_age) > 0:
                survival = 1 - subset_at_age['Is_Closed'].mean()
                survival_curve.append({'Age': age, 'Survival': survival})
        enrollment_survival_curves[name] = pd.DataFrame(survival_curve)

# ============================================================================
# 4. COHORT ANALYSIS - By Construction Era
# ============================================================================
print("\n" + "=" * 100)
print("4. COHORT ANALYSIS - Survival by Construction Era")
print("=" * 100)

# Define construction eras
eras = [
    ('Pre-1950', school_summary_valid['Year_Opened'] < 1950),
    ('1950-1969 (Post-War Boom)', (school_summary_valid['Year_Opened'] >= 1950) & (school_summary_valid['Year_Opened'] < 1970)),
    ('1970-1989 (Late Consolidation)', (school_summary_valid['Year_Opened'] >= 1970) & (school_summary_valid['Year_Opened'] < 1990)),
    ('1990-2009 (Modern Era)', (school_summary_valid['Year_Opened'] >= 1990) & (school_summary_valid['Year_Opened'] < 2010)),
    ('2010+ (Recent)', school_summary_valid['Year_Opened'] >= 2010)
]

print("\nSurvival by Construction Era:")
print("-" * 80)
print(f"{'Era':<35} {'Total':>8} {'Closed':>8} {'Survival Rate':>15} {'Avg Age':>10}")
print("-" * 80)

for name, condition in eras:
    subset = school_summary_valid[condition]
    if len(subset) > 0:
        total = len(subset)
        closed = subset['Is_Closed'].sum()
        survival_rate = (1 - subset['Is_Closed'].mean()) * 100
        avg_age = subset['Age'].mean()
        print(f"{name:<35} {total:>8} {closed:>8} {survival_rate:>14.1f}% {avg_age:>10.1f}")

# ============================================================================
# 5. VISUALIZATIONS
# ============================================================================

fig = plt.figure(figsize=(20, 12))

# Plot 1: Overall Survival Curve
ax1 = plt.subplot(2, 3, 1)
ax1.plot(cumulative_df['Age'], cumulative_df['Survival_Rate'] * 100, 
        linewidth=3, color='steelblue', label='Overall Survival')
ax1.axhline(y=50, color='red', linestyle='--', linewidth=2, label='50% Survival')
if not pd.isna(median_survival_age):
    ax1.axvline(x=median_survival_age, color='red', linestyle='--', linewidth=2)
ax1.axvline(x=60, color='purple', linestyle=':', linewidth=2, label='Age 60 (Theory)')
ax1.set_xlabel('Building Age (years)', fontsize=12)
ax1.set_ylabel('Survival Rate (%)', fontsize=12)
ax1.set_title('School Survival Curve by Age', fontsize=14, fontweight='bold')
ax1.grid(True, alpha=0.3)
ax1.legend()
ax1.set_ylim([0, 105])

# Plot 2: Survival Rate by Age Decade (Bar Chart)
ax2 = plt.subplot(2, 3, 2)
survival_plot = survival_by_age.dropna(subset=['Age_Midpoint'])
survival_plot = survival_plot[survival_plot['Age_Midpoint'] < 140]
bars = ax2.bar(survival_plot['Age_Midpoint'], 
              survival_plot['Survival_Rate_Pct'],
              width=8, alpha=0.7, edgecolor='black')
# Color bars
for i, (idx, row) in enumerate(survival_plot.iterrows()):
    if row['Survival_Rate_Pct'] > 90:
        bars[i].set_color('green')
    elif row['Survival_Rate_Pct'] > 80:
        bars[i].set_color('orange')
    else:
        bars[i].set_color('red')
ax2.axhline(y=50, color='red', linestyle='--', linewidth=2)
ax2.set_xlabel('Age Decade (midpoint)', fontsize=12)
ax2.set_ylabel('Survival Rate (%)', fontsize=12)
ax2.set_title('Survival Rate by Age Decade', fontsize=14, fontweight='bold')
ax2.grid(True, alpha=0.3, axis='y')

# Plot 3: Hazard Rate by Age
ax3 = plt.subplot(2, 3, 3)
ax3.plot(hazard_df.index * 10 + 5, hazard_df['Hazard_Rate_Pct'], 
        marker='o', markersize=8, linewidth=2, color='crimson')
ax3.fill_between(hazard_df.index * 10 + 5, 0, hazard_df['Hazard_Rate_Pct'], 
                alpha=0.3, color='crimson')
ax3.set_xlabel('Age Range (midpoint)', fontsize=12)
ax3.set_ylabel('Hazard Rate (%)', fontsize=12)
ax3.set_title('Conditional Closure Risk by Age', fontsize=14, fontweight='bold')
ax3.grid(True, alpha=0.3)

# Plot 4: Survival Curves by Enrollment Size
ax4 = plt.subplot(2, 3, 4)
colors = ['#e74c3c', '#f39c12', '#2ecc71', '#3498db']
for (name, _), color in zip(enrollment_categories, colors):
    if name in enrollment_survival_curves:
        curve = enrollment_survival_curves[name]
        ax4.plot(curve['Age'], curve['Survival'] * 100, 
                linewidth=2, label=name, color=color)
ax4.axhline(y=50, color='gray', linestyle='--', linewidth=1, alpha=0.5)
ax4.set_xlabel('Building Age (years)', fontsize=12)
ax4.set_ylabel('Survival Rate (%)', fontsize=12)
ax4.set_title('Survival Curves by Enrollment Size', fontsize=14, fontweight='bold')
ax4.legend()
ax4.grid(True, alpha=0.3)
ax4.set_ylim([0, 105])

# Plot 5: Schools at Each Age (Distribution)
ax5 = plt.subplot(2, 3, 5)
ages_open = school_summary_valid[~school_summary_valid['Is_Closed']]['Age']
ages_closed = school_summary_valid[school_summary_valid['Is_Closed']]['Age']
bins = range(0, 151, 10)
ax5.hist([ages_open, ages_closed], bins=bins, label=['Open', 'Closed'], 
        color=['steelblue', 'crimson'], alpha=0.7, edgecolor='black')
ax5.set_xlabel('Building Age (years)', fontsize=12)
ax5.set_ylabel('Number of Schools', fontsize=12)
ax5.set_title('School Age Distribution (Open vs Closed)', fontsize=14, fontweight='bold')
ax5.legend()
ax5.grid(True, alpha=0.3, axis='y')

# Plot 6: Survival by Era
ax6 = plt.subplot(2, 3, 6)
era_names = [name for name, _ in eras]
era_survival = []
for name, condition in eras:
    subset = school_summary_valid[condition]
    if len(subset) > 0:
        era_survival.append((1 - subset['Is_Closed'].mean()) * 100)
    else:
        era_survival.append(0)

bars = ax6.barh(era_names, era_survival, alpha=0.7, edgecolor='black')
for i, bar in enumerate(bars):
    if era_survival[i] > 90:
        bar.set_color('green')
    elif era_survival[i] > 80:
        bar.set_color('orange')
    else:
        bar.set_color('red')
ax6.axvline(x=50, color='red', linestyle='--', linewidth=2)
ax6.set_xlabel('Survival Rate (%)', fontsize=12)
ax6.set_ylabel('Construction Era', fontsize=12)
ax6.set_title('Survival Rate by Construction Era', fontsize=14, fontweight='bold')
ax6.grid(True, alpha=0.3, axis='x')

plt.tight_layout()
plt.savefig('school_survival_analysis.png', dpi=300, bbox_inches='tight')
print("\n" + "=" * 100)
print("Survival analysis complete! Saved to 'school_survival_analysis.png'")
print("=" * 100)
plt.show()

# ============================================================================
# KEY FINDINGS SUMMARY
# ============================================================================

print("\n" + "=" * 100)
print("KEY FINDINGS SUMMARY")
print("=" * 100)

print(f"\n1. MEDIAN SURVIVAL AGE: ", end="")
if pd.isna(median_survival_age):
    print("NOT REACHED (majority of schools survive past observed ages)")
else:
    print(f"{median_survival_age:.0f} years")

print(f"\n2. PEAK HAZARD PERIOD: Age {peak_hazard['Age_Range']} years")
print(f"   - {peak_hazard['Hazard_Rate_Pct']:.1f}% closure rate for schools surviving to this age")

print(f"\n3. SURVIVAL BY ENROLLMENT:")
for name, condition in enrollment_categories:
    subset = school_summary_valid[condition]
    if len(subset) > 0:
        survival = (1 - subset['Is_Closed'].mean()) * 100
        print(f"   - {name}: {survival:.1f}%")

print(f"\n4. AGE 60+ SURVIVAL: ", end="")
subset_60 = school_summary_valid[school_summary_valid['Age'] >= 60]
survival_60 = (1 - subset_60['Is_Closed'].mean()) * 100
print(f"{survival_60:.1f}% ({len(subset_60) - subset_60['Is_Closed'].sum()}/{len(subset_60)} schools)")

print(f"\n5. AGE 100+ SURVIVAL: ", end="")
subset_100 = school_summary_valid[school_summary_valid['Age'] >= 100]
if len(subset_100) > 0:
    survival_100 = (1 - subset_100['Is_Closed'].mean()) * 100
    print(f"{survival_100:.1f}% ({len(subset_100) - subset_100['Is_Closed'].sum()}/{len(subset_100)} schools)")
else:
    print("No schools at this age")

print("\n" + "=" * 100)