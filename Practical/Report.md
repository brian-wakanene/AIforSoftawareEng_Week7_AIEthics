**Audit Report: Racial Bias in the COMPAS Recidivism Risk Assessment Tool**
(IBM AI Fairness 360 Analysis – ProPublica Dataset)

An independent fairness audit using IBM’s AI Fairness 360 toolkit on the publicly available COMPAS dataset (n ≈ 6,172 African-American and Caucasian defendants) confirms significant racial disparities in the tool’s risk scores, replicating ProPublica’s 2016 findings with near-identical metrics.

**Key Quantitative Findings**
Disparate Impact Ratio: 0.442 (far below the commonly accepted 0.80 threshold under U.S. Equal Employment Opportunity Commission guidelines adapted to criminal justice contexts).
False Positive Rate (FPR):
– African-American defendants: 44.8%
– Caucasian defendants: 22.8%
→ FPR Difference = 22.0 percentage points
African-American defendants are falsely labeled high-risk roughly twice as often as Caucasian defendants with equivalent recidivism outcomes.
Accuracy is lower for African-American defendants (61.4%) than for Caucasian defendants (69.1%), indicating the model is both less fair and less reliable for the disadvantaged group.

**Source of Bias**
The primary source is historical training data that reflects systemic differences in arrest, charging, and conviction patterns rather than actual recidivism risk. Variables such as prior arrests and age – legitimate risk factors in isolation – become proxies for race when not properly constrained, amplifying existing inequities.
Visual Evidence

Decile score distributions show African-American defendants shifted markedly toward higher-risk categories.
Bar charts of false positive rates and high-risk classification proportions clearly illustrate the disproportionate harm.

**Recommended Remediation Steps**
Pre-processing mitigation: Apply Reweighing or Disparate Impact Remover to assign higher weights to underrepresented favorable outcomes during training.
In-processing fairness constraints: Retrain using Adversarial Debiasing or the MetaFair algorithm to enforce equalized odds or demographic parity.
Post-processing adjustment: Implement group-specific score thresholds (Equalized Odds post-processing) to balance false positive rates.
Operational safeguards: Mandate human-in-the-loop review for all high-risk classifications and independent third-party audits before deployment.
Transparency: Publish demographic parity metrics annually and grant defendants the right to request an explanation of their score.

**Conclusion**
The COMPAS tool, in its current form, exhibits statistically significant and substantively meaningful racial bias. Continued uncorrected use risks violating principles of equal protection and procedural justice. Immediate implementation of fairness-aware machine learning techniques is both technically feasible and ethically necessary.