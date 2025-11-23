
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from aif360.datasets import BinaryLabelDataset
from aif360.metrics import ClassificationMetric

# Load and filter 
df = pd.read_csv('compas-scores-two-years.csv')
df = df.query("race in ['African-American', 'Caucasian'] \
               and days_b_screening_arrest <= 30 \
               and days_b_screening_arrest >= -30 \
               and is_recid != -1 \
               and c_charge_degree != 'O'").copy()

# Labels and predictions
df['recid'] = df['two_year_recid']
df['predicted_high_risk'] = (df['decile_score'] >= 5).astype(int)

# Encode everything numerically (fixes the string error)
df['race_code'] = df['race'].map({'Caucasian': 0, 'African-American': 1})
df['sex_code']   = df['sex'].map({'Male': 0, 'Female': 1})
df['charge_code']= df['c_charge_degree'].map({'F': 1, 'M': 0})

# Build numeric dataframe for AIF360
features = ['sex_code', 'age', 'priors_count', 'charge_code', 'race_code']
data_df = df[features + ['recid', 'predicted_high_risk']].copy()

# Convert to AIF360 format
dataset_true = BinaryLabelDataset(
    df=data_df,
    label_names=['recid'],
    scores_names=['predicted_high_risk'],
    protected_attribute_names=['race_code'],
    privileged_protected_attributes=[[0]],
    unprivileged_protected_attributes=[[1]],
    favorable_label=0,
    unfavorable_label=1
)

dataset_pred = dataset_true.copy()
dataset_pred.labels = dataset_pred.scores  # treat COMPAS as the classifier

# Metrics
privileged_groups   = [{'race_code': 0}]
unprivileged_groups = [{'race_code': 1}]

metric = ClassificationMetric(dataset_true, dataset_pred,
                              privileged_groups=privileged_groups,
                              unprivileged_groups=unprivileged_groups)

# Results
print("=== COMPAS Racial Bias Audit (ProPublica 2016 replication) ===")
print(f"Disparate Impact               : {metric.disparate_impact():.3f}")
print(f"FPR – African-American         : {metric.false_positive_rate(privileged=False):.3f}")
print(f"FPR – Caucasian                : {metric.false_positive_rate(privileged=True):.3f}")
print(f"FPR Difference                 : {metric.false_positive_rate_difference():.3f}")
print(f"Accuracy – African-American    : {metric.accuracy(privileged=False):.3f}")
print(f"Accuracy – Caucasian           : {metric.accuracy(privileged=True):.3f}")

# Visualizations (fixed syntax)
plt.figure(figsize=(14, 10))

plt.subplot(2, 2, 1)
sns.histplot(data=df, x='decile_score', hue='race', multiple='dodge', 
             stat='density', common_norm=False, discrete=True)
plt.title('COMPAS Decile Score Distribution by Race')
plt.xlabel('COMPAS Decile Score (1–10)')

plt.subplot(2, 2, 2)
df.groupby('race')['predicted_high_risk'].mean().plot(kind='bar', color=['lightblue', 'orange'])
plt.title('% Classified as High Risk')
plt.ylabel('Proportion')
plt.ylim(0, 1)

plt.subplot(2, 2, 3)
fpr_df = pd.DataFrame({
    'Group': ['Caucasian', 'African-American'],
    'False Positive Rate': [metric.false_positive_rate(privileged=True),
                            metric.false_positive_rate(privileged=False)]
})
sns.barplot(data=fpr_df, x='Group', y='False Positive Rate', palette='husl')
plt.title('False Positive Rate by Race')
plt.ylim(0, 0.6)

plt.subplot(2, 2, 4)
sns.kdeplot(data=df[df['recid']==1], x='decile_score', hue='race', 
            fill=True, common_norm=False)
plt.title('Score Distribution Among Actual Recidivists')

plt.tight_layout()
plt.show()