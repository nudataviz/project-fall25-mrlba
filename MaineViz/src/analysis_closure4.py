import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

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
school_summary['Age'] = school_summary.apply(
    lambda row: row['Age_at_Closure'] if row['Is_Closed'] else row['Current_Age'], axis=1
)

# Filter valid data
school_summary_valid = school_summary[
    (school_summary['Year_Opened'].notna()) & 
    (school_summary['Age'] > 0) & 
    (school_summary['Age'] < 200)
].copy()

print("=" * 100)
print("AGE DISTRIBUTION & SURVIVORSHIP BIAS ANALYSIS")
print("=" * 100)

# ============================================================================
# 1. AGE DISTRIBUTION - How Many Schools at Each Age?
# ============================================================================
print("\n" + "=" * 100)
print("1. AGE DISTRIBUTION - School Population by Age Bracket")
print("=" * 100)

# Create age brackets
age_brackets = [0, 20, 40, 60, 80, 100, 120, 200]
age_labels = ['0-19', '20-39', '40-59', '60-79', '80-99', '100-119', '120+']

school_summary_valid['Age_Bracket'] = pd.cut(school_summary_valid['Age'], 
                                              bins=age_brackets, labels=age_labels)

# Count schools by age bracket and status
distribution = school_summary_valid.groupby(['Age_Bracket', 'Is_Closed']).size().unstack(fill_value=0)
distribution.columns = ['Open', 'Closed']
distribution['Total'] = distribution['Open'] + distribution['Closed']
distribution['% Open'] = (distribution['Open'] / distribution['Total'] * 100).round(1)
distribution['% Closed'] = (distribution['Closed'] / distribution['Total'] * 100).round(1)

print("\nSchool Distribution by Age Bracket:")
print(distribution.to_string())

print("\n" + "-" * 100)
print("KEY INSIGHTS:")
print("-" * 100)

# Find age brackets with most schools
max_total = distribution['Total'].max()
peak_age_bracket = distribution['Total'].idxmax()
print(f"Peak population: {peak_age_bracket} years ({max_total} schools)")

# Compare young vs old
young_total = distribution.loc[age_labels[0], 'Total']
old_total = distribution.loc[age_labels[-1], 'Total']
print(f"Schools age 0-19: {young_total}")
print(f"Schools age 120+: {old_total}")
print(f"Ratio (young:old): {young_total/old_total:.2f}:1")

# ============================================================================
# 2. ATTRITION ANALYSIS - Did Schools "Die Off" Over Time?
# ============================================================================
print("\n" + "=" * 100)
print("2. ATTRITION ANALYSIS - Historical School Population")
print("=" * 100)

# For each construction year, count how many schools were built
# Then show how many of those are still operating
construction_decades = list(range(1800, 2030, 10))
attrition_data = []

for decade in construction_decades:
    built_in_decade = school_summary_valid[
        (school_summary_valid['Year_Opened'] >= decade) & 
        (school_summary_valid['Year_Opened'] < decade + 10)
    ]
    
    if len(built_in_decade) > 0:
        total_built = len(built_in_decade)
        still_open = (~built_in_decade['Is_Closed']).sum()
        closed = built_in_decade['Is_Closed'].sum()
        survival_rate = (still_open / total_built * 100)
        avg_age = built_in_decade['Age'].mean()
        
        attrition_data.append({
            'Decade': f"{decade}s",
            'Built': total_built,
            'Still Open': still_open,
            'Closed': closed,
            'Survival Rate (%)': survival_rate,
            'Avg Age Now': avg_age
        })

attrition_df = pd.DataFrame(attrition_data)
print("\nSchools by Construction Decade (in our dataset):")
print(attrition_df.to_string(index=False))

print("\n" + "-" * 100)
print("SURVIVORSHIP BIAS CHECK:")
print("-" * 100)

# Pre-1900 schools
pre_1900 = attrition_df[attrition_df['Decade'].apply(lambda x: int(x[:-1]) < 1900)]
if len(pre_1900) > 0:
    pre_1900_built = pre_1900['Built'].sum()
    pre_1900_open = pre_1900['Still Open'].sum()
    print(f"Schools built before 1900: {pre_1900_built} in our dataset")
    print(f"  Still operating: {pre_1900_open} ({pre_1900_open/pre_1900_built*100:.1f}%)")
    print(f"  Note: This ONLY includes schools that still exist or closed recently.")
    print(f"        Hundreds more likely closed in 1950s-1970s consolidation.")

# 1950s-1960s schools (the boom)
boom_decades = attrition_df[attrition_df['Decade'].isin(['1950s', '1960s'])]
if len(boom_decades) > 0:
    boom_built = boom_decades['Built'].sum()
    boom_open = boom_decades['Still Open'].sum()
    print(f"\nSchools built 1950s-1960s: {boom_built} in our dataset")
    print(f"  Still operating: {boom_open} ({boom_open/boom_built*100:.1f}%)")

# ============================================================================
# 3. DETAILED AGE DISTRIBUTION (5-YEAR BINS)
# ============================================================================
print("\n" + "=" * 100)
print("3. DETAILED AGE DISTRIBUTION (5-Year Bins)")
print("=" * 100)

age_bins_detailed = list(range(0, 151, 5))
school_summary_valid['Age_Bin_5yr'] = pd.cut(school_summary_valid['Age'], 
                                              bins=age_bins_detailed)

detailed_dist = school_summary_valid.groupby(['Age_Bin_5yr', 'Is_Closed']).size().unstack(fill_value=0)
detailed_dist.columns = ['Open', 'Closed']
detailed_dist['Total'] = detailed_dist['Open'] + detailed_dist['Closed']
detailed_dist['% Open'] = (detailed_dist['Open'] / detailed_dist['Total'] * 100).round(1)

# Show only bins with schools
detailed_dist_filtered = detailed_dist[detailed_dist['Total'] > 0]

print("\nAge Distribution (5-year bins with >5 schools):")
print(detailed_dist_filtered[detailed_dist_filtered['Total'] >= 5].to_string())

# ============================================================================
# 4. SURVIVOR ANALYSIS - Are Old Schools Rare or Common?
# ============================================================================
print("\n" + "=" * 100)
print("4. SURVIVOR ANALYSIS - Rarity vs. Commonality")
print("=" * 100)

# Calculate cumulative percentiles
school_summary_sorted = school_summary_valid.sort_values('Age')
school_summary_sorted['Percentile'] = school_summary_sorted.index / len(school_summary_sorted) * 100

# Find age at different percentiles
percentiles = [50, 75, 90, 95, 99]
print("\nAge Percentiles (all schools in dataset):")
for p in percentiles:
    age_at_p = school_summary_sorted[school_summary_sorted['Percentile'] <= p]['Age'].max()
    print(f"  {p}th percentile: {age_at_p:.0f} years")

# How many schools at extreme ages?
extreme_ages = [100, 120, 140, 160, 180]
print("\n" + "-" * 100)
print("Number of Schools at Extreme Ages:")
print("-" * 100)
for age in extreme_ages:
    n_schools = (school_summary_valid['Age'] >= age).sum()
    pct_of_total = n_schools / len(school_summary_valid) * 100
    n_open = ((school_summary_valid['Age'] >= age) & (~school_summary_valid['Is_Closed'])).sum()
    survival_pct = (n_open / n_schools * 100) if n_schools > 0 else 0
    print(f"Age {age}+: {n_schools} schools ({pct_of_total:.1f}% of total), {n_open} open ({survival_pct:.1f}% survival)")

# ============================================================================
# 5. VISUALIZATIONS
# ============================================================================

fig = plt.figure(figsize=(20, 12))

# Plot 1: Stacked bar chart - Schools by age bracket
ax1 = plt.subplot(2, 3, 1)
x = range(len(distribution))
ax1.bar(x, distribution['Open'], label='Open', color='steelblue', edgecolor='black')
ax1.bar(x, distribution['Closed'], bottom=distribution['Open'], 
       label='Closed', color='crimson', edgecolor='black')
ax1.set_xticks(x)
ax1.set_xticklabels(distribution.index, rotation=45)
ax1.set_xlabel('Age Bracket (years)', fontsize=12)
ax1.set_ylabel('Number of Schools', fontsize=12)
ax1.set_title('School Population by Age Bracket\n(Stacked: Open vs Closed)', 
             fontsize=14, fontweight='bold')
ax1.legend()
ax1.grid(True, alpha=0.3, axis='y')

# Add total labels on top
for i, (idx, row) in enumerate(distribution.iterrows()):
    ax1.text(i, row['Total'] + 2, str(row['Total']), 
            ha='center', va='bottom', fontweight='bold')

# Plot 2: Percentage open/closed by age bracket
ax2 = plt.subplot(2, 3, 2)
x = range(len(distribution))
ax2.bar(x, distribution['% Open'], label='% Open', color='green', alpha=0.7, edgecolor='black')
ax2.bar(x, distribution['% Closed'], bottom=distribution['% Open'], 
       label='% Closed', color='red', alpha=0.7, edgecolor='black')
ax2.set_xticks(x)
ax2.set_xticklabels(distribution.index, rotation=45)
ax2.set_xlabel('Age Bracket (years)', fontsize=12)
ax2.set_ylabel('Percentage', fontsize=12)
ax2.set_title('Survival Rate by Age Bracket\n(% Open vs % Closed)', 
             fontsize=14, fontweight='bold')
ax2.axhline(y=50, color='black', linestyle='--', linewidth=1, alpha=0.5)
ax2.legend()
ax2.grid(True, alpha=0.3, axis='y')
ax2.set_ylim([0, 105])

# Plot 3: Schools built per decade
ax3 = plt.subplot(2, 3, 3)
ax3.bar(range(len(attrition_df)), attrition_df['Built'], 
       color='steelblue', alpha=0.7, edgecolor='black')
ax3.set_xticks(range(len(attrition_df)))
ax3.set_xticklabels(attrition_df['Decade'], rotation=45)
ax3.set_xlabel('Construction Decade', fontsize=12)
ax3.set_ylabel('Schools in Dataset', fontsize=12)
ax3.set_title('Schools by Construction Decade\n(In Current Dataset Only)', 
             fontsize=14, fontweight='bold')
ax3.grid(True, alpha=0.3, axis='y')

# Plot 4: Survival rate by construction decade
ax4 = plt.subplot(2, 3, 4)
colors = ['green' if x > 85 else 'orange' if x > 75 else 'red' 
         for x in attrition_df['Survival Rate (%)']]
ax4.bar(range(len(attrition_df)), attrition_df['Survival Rate (%)'], 
       color=colors, alpha=0.7, edgecolor='black')
ax4.set_xticks(range(len(attrition_df)))
ax4.set_xticklabels(attrition_df['Decade'], rotation=45)
ax4.set_xlabel('Construction Decade', fontsize=12)
ax4.set_ylabel('Survival Rate (%)', fontsize=12)
ax4.set_title('Survival Rate by Construction Decade', 
             fontsize=14, fontweight='bold')
ax4.axhline(y=50, color='black', linestyle='--', linewidth=2)
ax4.grid(True, alpha=0.3, axis='y')
ax4.set_ylim([0, 105])

# Plot 5: Detailed histogram (5-year bins)
ax5 = plt.subplot(2, 3, 5)
ages_open = school_summary_valid[~school_summary_valid['Is_Closed']]['Age']
ages_closed = school_summary_valid[school_summary_valid['Is_Closed']]['Age']
bins = list(range(0, 151, 5))
ax5.hist([ages_open, ages_closed], bins=bins, label=['Open', 'Closed'],
        color=['steelblue', 'crimson'], alpha=0.7, edgecolor='black', stacked=True)
ax5.set_xlabel('Building Age (years)', fontsize=12)
ax5.set_ylabel('Number of Schools', fontsize=12)
ax5.set_title('Detailed Age Distribution\n(5-year bins, stacked)', 
             fontsize=14, fontweight='bold')
ax5.legend()
ax5.grid(True, alpha=0.3, axis='y')

# Plot 6: Cumulative distribution
ax6 = plt.subplot(2, 3, 6)
# Calculate cumulative counts
ages_sorted = np.sort(school_summary_valid['Age'])
cumulative_counts = np.arange(1, len(ages_sorted) + 1)
cumulative_pct = cumulative_counts / len(ages_sorted) * 100

ax6.plot(ages_sorted, cumulative_pct, linewidth=2, color='steelblue')
ax6.fill_between(ages_sorted, 0, cumulative_pct, alpha=0.3, color='steelblue')
ax6.axhline(y=50, color='red', linestyle='--', linewidth=2, label='50th percentile')
ax6.axhline(y=75, color='orange', linestyle='--', linewidth=2, label='75th percentile')
ax6.axhline(y=90, color='purple', linestyle='--', linewidth=2, label='90th percentile')
ax6.set_xlabel('Building Age (years)', fontsize=12)
ax6.set_ylabel('Cumulative Percentage', fontsize=12)
ax6.set_title('Cumulative Age Distribution\n(What % of schools are younger than X?)', 
             fontsize=14, fontweight='bold')
ax6.legend()
ax6.grid(True, alpha=0.3)
ax6.set_ylim([0, 105])

plt.tight_layout()
plt.savefig('age_distribution_survivorship.png', dpi=300, bbox_inches='tight')
print("\n" + "=" * 100)
print("Visualizations saved to 'age_distribution_survivorship.png'")
print("=" * 100)

# ============================================================================
# 6. FINAL SURVIVORSHIP VERDICT
# ============================================================================
print("\n" + "=" * 100)
print("SURVIVORSHIP BIAS VERDICT")
print("=" * 100)

# Count schools in different age categories
very_old = (school_summary_valid['Age'] >= 100).sum()
old = ((school_summary_valid['Age'] >= 60) & (school_summary_valid['Age'] < 100)).sum()
middle = ((school_summary_valid['Age'] >= 40) & (school_summary_valid['Age'] < 60)).sum()
young = (school_summary_valid['Age'] < 40).sum()

total = len(school_summary_valid)

print(f"\nSchool Age Distribution (n={total}):")
print(f"  Age 100+:  {very_old:>3} schools ({very_old/total*100:>5.1f}%)")
print(f"  Age 60-99: {old:>3} schools ({old/total*100:>5.1f}%)")
print(f"  Age 40-59: {middle:>3} schools ({middle/total*100:>5.1f}%)")
print(f"  Age 0-39:  {young:>3} schools ({young/total*100:>5.1f}%)")

print("\n" + "-" * 100)
print("INTERPRETATION:")
print("-" * 100)

if very_old > 50:
    print(f"✓ OLD SCHOOLS ARE COMMON: {very_old} schools age 100+ exist in dataset")
    print("  These are not rare outliers - there's a substantial population of century-old schools")
else:
    print(f"✓ OLD SCHOOLS ARE RARE SURVIVORS: Only {very_old} schools age 100+ in dataset")
    print("  These represent the small fraction that survived multiple consolidation waves")

very_old_open = ((school_summary_valid['Age'] >= 100) & (~school_summary_valid['Is_Closed'])).sum()
very_old_survival = very_old_open / very_old * 100 if very_old > 0 else 0

print(f"\n✓ SURVIVAL RATE AT 100+: {very_old_survival:.1f}% ({very_old_open}/{very_old} schools)")
if very_old_survival > 90:
    print("  Once schools reach 100 years, they almost never close")
    print("  This suggests extreme selection - only the strongest survived to this age")
else:
    print("  Even old schools face closure risk")

# Compare to young schools
young_open = ((school_summary_valid['Age'] < 40) & (~school_summary_valid['Is_Closed'])).sum()
young_survival = young_open / young * 100 if young > 0 else 0

print(f"\n✓ SURVIVAL RATE AT <40: {young_survival:.1f}% ({young_open}/{young} schools)")
print(f"  Difference: {very_old_survival - young_survival:+.1f} percentage points")

if very_old_survival > young_survival:
    print("\n>>> CONCLUSION: Strong survivorship bias effect detected")
    print("    Old schools survive BETTER because weak schools already closed decades ago")
    print("    The high survival rate at 100+ reflects selection, not building durability")
else:
    print("\n>>> CONCLUSION: Minimal survivorship bias")
    print("    Young and old schools have similar survival rates")

print("\n" + "=" * 100)