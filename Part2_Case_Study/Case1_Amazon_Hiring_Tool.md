**Case 1: Amazon’s Biased Hiring Tool**

Source of the bias

Primarily training data bias (historical bias).
The model was trained on résumés submitted to Amazon over a 10-year period, during which the tech industry (and Amazon’s own workforce) was heavily male-dominated.
Patterns correlated with male success (e.g., graduation from certain universities, use of terms like “executed” or “captured,” participation in male-dominated activities) were learned as proxies for hiring success.
The system explicitly downgraded résumés containing words such as “women’s” (e.g., “women’s chess club captain”) because such patterns rarely appeared in successful past hires.
Secondary contributing factor: lack of explicit fairness constraints during training.

Three concrete fixes to make the tool fairer

1. Remove or neutralize protected attributes and strong proxies
Pre-process résumés to strip gender-specific terms (e.g., “women’s,” names, pronouns) and redact university names or graduation years that serve as indirect proxies.
2. Apply adversarial debiasing or demographic parity constraints during training.
Re-weight or oversample underrepresented groups in the training data, or use synthetic balanced data generation (SMOTE, CTGAN).
3. Post-training fairness adjustment + human-in-the-loop
Apply equalized odds or equal opportunity post-processing (Hardt et al., 2016).
Ensure final candidate shortlists are audited by humans for demographic balance before being shown to recruiters.

Metrics to evaluate fairness post-correction

Demographic parity (selection rate same across gender groups).
Equal opportunity (true positive rate same across groups for equally qualified candidates).
Disparate impact ratio (selection rate of protected group / selection rate of majority group; ideally between 0.8 and 1.25 under U.S. 4/5ths rule).
Calibration by group (candidates with the same predicted score have the same actual hiring probability regardless of gender).
Counterfactual fairness testing (e.g., flipping gender in identical résumés should not change ranking significantly).