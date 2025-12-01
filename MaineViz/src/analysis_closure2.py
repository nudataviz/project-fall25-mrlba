import pandas as pd
import numpy as np
from scipy import stats
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix
import warnings
warnings.filterwarnings('ignore')

# Load data
df = pd.read_csv('data/full_enrollment_with_closure.csv')

# Data preparation (same as before)
df['Year Opened'] = pd.to_numeric(df['Year Opened'], errors='coerce')
df['Year Closed Final'] = pd.to_numeric(df['Year Closed Final'], errors='coerce')
df['Econ_Disadvantaged'] = pd.to_numeric(df['Econ_Disadvantaged'], errors='coerce')
df['Not_Econ_Disadvantaged'] = pd.to_numeric(df['Not_Econ_Disadvantaged'], errors='coerce')
df['Total_Enrollment'] = df['k12student_k12studentstudentidentifierstate (DISTINCT_COUNT)']
df['Pct_Econ_Disadvantaged'] = (df['Econ_Disadvantaged'] / df['Total_Enrollment'] * 100)
df['Is_Closed'] = df['closure_confirmed'].notna() & (df['closure_confirmed'] != 'NaN')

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

school_summary['Current_Age'] = 2025 - school_summary['Year_Opened']
school_summary['Age_at_Closure'] = school_summary['Year_Closed'] - school_summary['Year_Opened']
school_summary['Enrollment_Change'] = school_summary['Final_Enrollment'] - school_summary['Max_Enrollment']
school_summary['Enrollment_Change_Pct'] = (school_summary['Enrollment_Change'] / school_summary['Max_Enrollment'] * 100)
school_summary['Years_Tracked'] = school_summary['Last_Year'] - school_summary['First_Year']

school_summary_valid = school_summary[school_summary['Year_Opened'].notna()].copy()
closed_schools = school_summary_valid[school_summary_valid['Is_Closed'] == True].copy()
open_schools = school_summary_valid[school_summary_valid['Is_Closed'] == False].copy()

print("=" * 100)
print("DEEP STATISTICAL ANALYSIS - MAINE SCHOOL CLOSURES")
print("=" * 100)

# ============================================================================
# 1. CORRELATION ANALYSIS
# ============================================================================
print("\n" + "=" * 100)
print("1. CORRELATION ANALYSIS - Which factors correlate with closure?")
print("=" * 100)

# Create analysis dataset
analysis_df = school_summary_valid.copy()
analysis_df['Age'] = analysis_df['Current_Age'].fillna(analysis_df['Age_at_Closure'])

# Calculate correlations with closure
correlations = pd.DataFrame({
    'Variable': ['Age', 'Final Enrollment', 'Enrollment Change %', 'Avg % Econ Disadvantaged'],
    'Correlation with Closure': [
        analysis_df[['Age', 'Is_Closed']].corr().iloc[0, 1],
        analysis_df[['Final_Enrollment', 'Is_Closed']].corr().iloc[0, 1],
        analysis_df[['Enrollment_Change_Pct', 'Is_Closed']].corr().iloc[0, 1],
        analysis_df[['Avg_Pct_Disadvantaged', 'Is_Closed']].corr().iloc[0, 1]
    ]
})
correlations['Absolute Correlation'] = correlations['Correlation with Closure'].abs()
correlations = correlations.sort_values('Absolute Correlation', ascending=False)

print("\nCorrelation with School Closure:")
print(correlations.to_string(index=False))

# Correlation matrix between predictors
predictor_corr = analysis_df[['Age', 'Final_Enrollment', 'Enrollment_Change_Pct', 'Avg_Pct_Disadvantaged']].corr()
print("\n\nCorrelation Matrix Between Predictors:")
print(predictor_corr.round(3))

# ============================================================================
# 2. LOGISTIC REGRESSION - Quantify Effect Sizes
# ============================================================================
print("\n" + "=" * 100)
print("2. LOGISTIC REGRESSION - Quantifying Predictor Effects")
print("=" * 100)

# Prepare data for regression
reg_data = analysis_df[['Age', 'Final_Enrollment', 'Avg_Pct_Disadvantaged', 'Is_Closed']].dropna()
X = reg_data[['Age', 'Final_Enrollment', 'Avg_Pct_Disadvantaged']]
y = reg_data['Is_Closed'].astype(int)

# Standardize features for interpretability
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Fit logistic regression
log_reg = LogisticRegression(random_state=42, max_iter=1000)
log_reg.fit(X_scaled, y)

# Calculate odds ratios (for 1 SD increase)
odds_ratios = np.exp(log_reg.coef_[0])

print("\nLogistic Regression Results:")
print(f"Model Accuracy: {log_reg.score(X_scaled, y):.3f}")
print(f"AUC-ROC Score: {roc_auc_score(y, log_reg.predict_proba(X_scaled)[:, 1]):.3f}")

print("\n" + "-" * 80)
print(f"{'Predictor':<30} {'Coefficient':<15} {'Odds Ratio':<15} {'Interpretation'}")
print("-" * 80)

predictors = ['Age', 'Final Enrollment', '% Econ Disadvantaged']
for i, pred in enumerate(predictors):
    coef = log_reg.coef_[0][i]
    or_val = odds_ratios[i]
    
    if i == 1:  # Enrollment (negative relationship)
        interp = f"{((1-or_val)*100):.1f}% lower odds per 1 SD increase"
    else:
        interp = f"{((or_val-1)*100):.1f}% higher odds per 1 SD increase"
    
    print(f"{pred:<30} {coef:>14.3f} {or_val:>14.3f} {interp}")

# Feature importance (absolute coefficient values)
print("\n" + "-" * 80)
print("Feature Importance (Standardized Coefficients):")
print("-" * 80)
feature_importance = pd.DataFrame({
    'Feature': predictors,
    'Abs Coefficient': np.abs(log_reg.coef_[0])
}).sort_values('Abs Coefficient', ascending=False)
print(feature_importance.to_string(index=False))

# ============================================================================
# 3. ENROLLMENT THRESHOLD ANALYSIS
# ============================================================================
print("\n" + "=" * 100)
print("3. ENROLLMENT THRESHOLD ANALYSIS - Finding Critical Points")
print("=" * 100)

# Test different enrollment thresholds
thresholds = [100, 125, 150, 175, 200, 250, 300]
threshold_results = []

for thresh in thresholds:
    closed_below = (closed_schools['Final_Enrollment'] < thresh).sum()
    closed_total = len(closed_schools)
    open_below = (open_schools['Final_Enrollment'] < thresh).sum()
    open_total = len(open_schools)
    
    # Calculate closure rate for schools below threshold
    total_below = closed_below + open_below
    closure_rate_below = (closed_below / total_below * 100) if total_below > 0 else 0
    
    # Calculate closure rate for schools above threshold
    closed_above = closed_total - closed_below
    open_above = open_total - open_below
    total_above = closed_above + open_above
    closure_rate_above = (closed_above / total_above * 100) if total_above > 0 else 0
    
    threshold_results.append({
        'Threshold': thresh,
        'Closed Below': closed_below,
        'Total Below': total_below,
        'Closure Rate Below (%)': closure_rate_below,
        'Closure Rate Above (%)': closure_rate_above,
        'Difference (%)': closure_rate_below - closure_rate_above
    })

threshold_df = pd.DataFrame(threshold_results)
print("\nClosure Rates by Enrollment Threshold:")
print(threshold_df.to_string(index=False))

optimal_threshold = threshold_df.loc[threshold_df['Difference (%)'].idxmax()]
print(f"\n>>> OPTIMAL THRESHOLD: {optimal_threshold['Threshold']:.0f} students")
print(f"    Closure rate below threshold: {optimal_threshold['Closure Rate Below (%)']:.1f}%")
print(f"    Closure rate above threshold: {optimal_threshold['Closure Rate Above (%)']:.1f}%")
print(f"    Difference: {optimal_threshold['Difference (%)']:.1f} percentage points")

# ============================================================================
# 4. AGE THRESHOLD ANALYSIS
# ============================================================================
print("\n" + "=" * 100)
print("4. AGE THRESHOLD ANALYSIS - Testing Obsolescence Theory")
print("=" * 100)

age_thresholds = [30, 40, 50, 60, 70]
age_results = []

for thresh in age_thresholds:
    closed_above = (closed_schools['Age_at_Closure'] >= thresh).sum()
    open_above = (open_schools['Current_Age'] >= thresh).sum()
    total_above = closed_above + open_above
    closure_rate_above = (closed_above / total_above * 100) if total_above > 0 else 0
    
    closed_below = len(closed_schools) - closed_above
    open_below = len(open_schools) - open_above
    total_below = closed_below + open_below
    closure_rate_below = (closed_below / total_below * 100) if total_below > 0 else 0
    
    age_results.append({
        'Age Threshold': thresh,
        'Closed Above': closed_above,
        'Total Above': total_above,
        'Closure Rate Above (%)': closure_rate_above,
        'Closure Rate Below (%)': closure_rate_below,
        'Difference (%)': closure_rate_above - closure_rate_below
    })

age_df = pd.DataFrame(age_results)
print("\nClosure Rates by Age Threshold:")
print(age_df.to_string(index=False))

print("\n>>> KEY FINDING: Age alone is NOT a strong predictor")
print(f"    Even at age 60+, closure rate is only {age_df[age_df['Age Threshold']==60]['Closure Rate Above (%)'].values[0]:.1f}%")
print(f"    Below age 40, closure rate is {age_df[age_df['Age Threshold']==40]['Closure Rate Below (%)'].values[0]:.1f}%")

# ============================================================================
# 5. COMPOUND RISK ANALYSIS
# ============================================================================
print("\n" + "=" * 100)
print("5. COMPOUND RISK ANALYSIS - Multiple Risk Factors")
print("=" * 100)

# Define risk criteria
analysis_df['Low_Enrollment'] = analysis_df['Final_Enrollment'] < 150
analysis_df['Old_Building'] = analysis_df['Age'] >= 60
analysis_df['High_Disadvantage'] = analysis_df['Avg_Pct_Disadvantaged'] >= 50
analysis_df['Declining_Enrollment'] = analysis_df['Enrollment_Change_Pct'] < -20

# Count risk factors
analysis_df['Risk_Factor_Count'] = (
    analysis_df['Low_Enrollment'].astype(int) +
    analysis_df['Old_Building'].astype(int) +
    analysis_df['High_Disadvantage'].astype(int) +
    analysis_df['Declining_Enrollment'].astype(int)
)

# Closure rate by number of risk factors
compound_risk = analysis_df.groupby('Risk_Factor_Count').agg({
    'Is_Closed': ['sum', 'count', 'mean']
}).reset_index()
compound_risk.columns = ['Risk Factors', 'Closed', 'Total', 'Closure Rate']
compound_risk['Closure Rate (%)'] = compound_risk['Closure Rate'] * 100

print("\nClosure Rate by Number of Risk Factors:")
print(compound_risk[['Risk Factors', 'Closed', 'Total', 'Closure Rate (%)']].to_string(index=False))

# Specific risk combinations
print("\n" + "-" * 80)
print("High-Risk Combinations:")
print("-" * 80)

combinations = [
    ('Low Enrollment ONLY', analysis_df['Low_Enrollment'] & ~analysis_df['Old_Building']),
    ('Old Building ONLY', ~analysis_df['Low_Enrollment'] & analysis_df['Old_Building']),
    ('Low Enrollment + Old Building', analysis_df['Low_Enrollment'] & analysis_df['Old_Building']),
    ('Low Enrollment + High Disadvantage', analysis_df['Low_Enrollment'] & analysis_df['High_Disadvantage']),
    ('All Three Risk Factors', analysis_df['Low_Enrollment'] & analysis_df['Old_Building'] & analysis_df['High_Disadvantage'])
]

for name, condition in combinations:
    subset = analysis_df[condition]
    if len(subset) > 0:
        closure_rate = subset['Is_Closed'].mean() * 100
        n_closed = subset['Is_Closed'].sum()
        n_total = len(subset)
        print(f"{name:<40} {n_closed:>3}/{n_total:<3} = {closure_rate:>5.1f}%")

# ============================================================================
# 6. ENROLLMENT DECLINE ANALYSIS
# ============================================================================
print("\n" + "=" * 100)
print("6. ENROLLMENT DECLINE PATTERN ANALYSIS")
print("=" * 100)

# Compare enrollment change between closed and open
print("\nEnrollment Change Statistics:")
print("-" * 80)
print(f"{'Group':<20} {'Mean Change (%)':<20} {'Median Change (%)':<20} {'SD'}")
print("-" * 80)
print(f"{'Closed Schools':<20} {closed_schools['Enrollment_Change_Pct'].mean():>19.1f} {closed_schools['Enrollment_Change_Pct'].median():>19.1f} {closed_schools['Enrollment_Change_Pct'].std():>10.1f}")
print(f"{'Open Schools':<20} {open_schools['Enrollment_Change_Pct'].mean():>19.1f} {open_schools['Enrollment_Change_Pct'].median():>19.1f} {open_schools['Enrollment_Change_Pct'].std():>10.1f}")

# Statistical test
t_stat, p_val = stats.ttest_ind(closed_schools['Enrollment_Change_Pct'].dropna(),
                                 open_schools['Enrollment_Change_Pct'].dropna())
print(f"\nT-test: t = {t_stat:.3f}, p = {p_val:.4f}")

# Categorize by decline severity
decline_categories = [
    ('Growing (>0%)', analysis_df['Enrollment_Change_Pct'] > 0),
    ('Stable (0% to -10%)', (analysis_df['Enrollment_Change_Pct'] <= 0) & (analysis_df['Enrollment_Change_Pct'] > -10)),
    ('Declining (-10% to -30%)', (analysis_df['Enrollment_Change_Pct'] <= -10) & (analysis_df['Enrollment_Change_Pct'] > -30)),
    ('Severe Decline (< -30%)', analysis_df['Enrollment_Change_Pct'] <= -30)
]

print("\n" + "-" * 80)
print("Closure Rate by Enrollment Change Pattern:")
print("-" * 80)
for name, condition in decline_categories:
    subset = analysis_df[condition]
    if len(subset) > 0:
        closure_rate = subset['Is_Closed'].mean() * 100
        n_closed = subset['Is_Closed'].sum()
        n_total = len(subset)
        print(f"{name:<30} {n_closed:>3}/{n_total:<4} = {closure_rate:>5.1f}%")

# ============================================================================
# 7. TIME-TO-CLOSURE ANALYSIS
# ============================================================================
print("\n" + "=" * 100)
print("7. TIME-TO-CLOSURE ANALYSIS")
print("=" * 100)

# Years tracked before closure
closed_schools['Years_Tracked'] = closed_schools['Last_Year'] - closed_schools['First_Year']

print("\nYears from First Data Report to Closure:")
print(closed_schools['Years_Tracked'].describe())

# By enrollment size at closure
enrollment_bins = [0, 100, 200, 300, 1000]
enrollment_labels = ['<100', '100-200', '200-300', '>300']
closed_schools['Enrollment_Bin'] = pd.cut(closed_schools['Final_Enrollment'], 
                                           bins=enrollment_bins, labels=enrollment_labels)

print("\n" + "-" * 80)
print("Average Years Tracked by Final Enrollment Size:")
print("-" * 80)
time_by_enrollment = closed_schools.groupby('Enrollment_Bin')['Years_Tracked'].agg(['mean', 'median', 'count'])
print(time_by_enrollment)

# ============================================================================
# 8. ECONOMIC DISADVANTAGE DEEP DIVE
# ============================================================================
print("\n" + "=" * 100)
print("8. ECONOMIC DISADVANTAGE ANALYSIS")
print("=" * 100)

disadvantage_thresholds = [30, 40, 50, 60, 70]
disadvantage_results = []

for thresh in disadvantage_thresholds:
    closed_above = (closed_schools['Avg_Pct_Disadvantaged'] >= thresh).sum()
    open_above = (open_schools['Avg_Pct_Disadvantaged'] >= thresh).sum()
    total_above = closed_above + open_above
    closure_rate = (closed_above / total_above * 100) if total_above > 0 else 0
    
    disadvantage_results.append({
        'Threshold (%)': thresh,
        'Schools Above': total_above,
        'Closed': closed_above,
        'Closure Rate (%)': closure_rate
    })

disadvantage_df = pd.DataFrame(disadvantage_results)
print("\nClosure Rate by % Economically Disadvantaged:")
print(disadvantage_df.to_string(index=False))

# Quartile analysis
all_schools = pd.concat([closed_schools, open_schools])
all_schools['Disadvantage_Quartile'] = pd.qcut(all_schools['Avg_Pct_Disadvantaged'].dropna(), 
                                                q=4, labels=['Q1 (Lowest)', 'Q2', 'Q3', 'Q4 (Highest)'])

print("\n" + "-" * 80)
print("Closure Rate by Economic Disadvantage Quartile:")
print("-" * 80)
quartile_analysis = all_schools.groupby('Disadvantage_Quartile').agg({
    'Is_Closed': ['sum', 'count', 'mean']
}).reset_index()
quartile_analysis.columns = ['Quartile', 'Closed', 'Total', 'Closure Rate']
quartile_analysis['Closure Rate (%)'] = quartile_analysis['Closure Rate'] * 100
print(quartile_analysis[['Quartile', 'Closed', 'Total', 'Closure Rate (%)']].to_string(index=False))

# ============================================================================
# 9. OUTLIER ANALYSIS
# ============================================================================
print("\n" + "=" * 100)
print("9. OUTLIER ANALYSIS - Exceptions to the Pattern")
print("=" * 100)

# Young schools that closed
young_closed = closed_schools[closed_schools['Age_at_Closure'] < 30].sort_values('Age_at_Closure')
print(f"\nYoung Schools That Closed (Age < 30 years): {len(young_closed)}")
if len(young_closed) > 0:
    print("\nTop 5 Youngest Closures:")
    print(young_closed[['School_Name', 'Age_at_Closure', 'Final_Enrollment', 'Avg_Pct_Disadvantaged']].head().to_string(index=False))

# Old schools still open
old_open = open_schools[open_schools['Current_Age'] > 70].sort_values('Current_Age', ascending=False)
print(f"\n\nOld Schools Still Operating (Age > 70 years): {len(old_open)}")
if len(old_open) > 0:
    print("\nTop 5 Oldest Operating Schools:")
    print(old_open[['School_Name', 'Current_Age', 'Final_Enrollment', 'Avg_Pct_Disadvantaged']].head().to_string(index=False))

# High-enrollment closures
high_enrollment_closed = closed_schools[closed_schools['Final_Enrollment'] > 250].sort_values('Final_Enrollment', ascending=False)
print(f"\n\nHigh-Enrollment Closures (>250 students): {len(high_enrollment_closed)}")
if len(high_enrollment_closed) > 0:
    print("\nTop 5 Largest Closures:")
    print(high_enrollment_closed[['School_Name', 'Final_Enrollment', 'Age_at_Closure', 'Avg_Pct_Disadvantaged']].head().to_string(index=False))

# ============================================================================
# 10. PREDICTIVE POWER SUMMARY
# ============================================================================
print("\n" + "=" * 100)
print("10. PREDICTIVE POWER SUMMARY - What Matters Most?")
print("=" * 100)

# Effect size comparison (Cohen's d)
def cohens_d(group1, group2):
    n1, n2 = len(group1), len(group2)
    var1, var2 = group1.var(), group2.var()
    pooled_std = np.sqrt(((n1-1)*var1 + (n2-1)*var2) / (n1+n2-2))
    return (group1.mean() - group2.mean()) / pooled_std

effect_sizes = {
    'Final Enrollment': cohens_d(open_schools['Final_Enrollment'], closed_schools['Final_Enrollment']),
    'Age': cohens_d(open_schools['Current_Age'], closed_schools['Age_at_Closure']),
    '% Econ Disadvantaged': cohens_d(open_schools['Avg_Pct_Disadvantaged'], closed_schools['Avg_Pct_Disadvantaged']),
    'Enrollment Change %': cohens_d(open_schools['Enrollment_Change_Pct'], closed_schools['Enrollment_Change_Pct'])
}

effect_df = pd.DataFrame(list(effect_sizes.items()), columns=['Predictor', "Cohen's d"])
effect_df = effect_df.sort_values("Cohen's d", key=abs, ascending=False)
effect_df['Effect Size Category'] = effect_df["Cohen's d"].abs().apply(
    lambda x: 'Large (>0.8)' if x > 0.8 else 'Medium (0.5-0.8)' if x > 0.5 else 'Small (0.2-0.5)' if x > 0.2 else 'Negligible (<0.2)'
)

print("\nEffect Sizes (Cohen's d) - Closed vs. Open Schools:")
print("-" * 80)
print(effect_df.to_string(index=False))

print("\n" + "=" * 100)
print("ANALYSIS COMPLETE")
print("=" * 100)