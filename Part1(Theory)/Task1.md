**Q1: Define algorithmic bias and provide two examples of how it manifests in AI systems.**

Algorithmic bias refers to systematic and unfair discrimination in the outputs or decisions of an AI system, caused by biases present in the training data, model design, or deployment context. It results in certain groups being treated less favorably than others without justification.
Two examples:

Facial recognition systems: Many commercial facial recognition models (e.g., early versions from major tech companies) have significantly higher error rates for darker-skinned individuals and women compared to lighter-skinned men, due to under-representation of these groups in training datasets.
Recruitment tools: Amazon’s experimental AI recruiting tool (scrapped in 2018) downgraded résumés containing words like “women’s” (e.g., “women’s chess club”) and favored candidates from backgrounds similar to the male-dominated existing workforce because it was trained on 10 years of mostly male résumés.

**Q2: Explain the difference between transparency and explainability in AI. Why are both important?**

Transparency: Refers to the openness and understandability of the entire AI system—its data sources, training processes, model architecture, parameters, and decision-making pipeline. It answers “How was the system built and how does it operate overall?”
Explainability (or interpretability): Focuses specifically on the ability to understand and articulate why a particular decision or prediction was made by the model for a specific input. It answers “Why did the model output X in this case?”

They are both important in that:

Transparency enables external auditing, accountability, reproducibility, and trust-building across stakeholders (regulators, users, developers).
Explainability is critical for users to trust individual decisions, detect errors, ensure fairness, and meet legal requirements (e.g., “right to explanation” under GDPR). In high-stakes domains (healthcare, criminal justice, finance), explainability can be essential for human oversight and recourse.

**Q3: How does GDPR (General Data Protection Regulation) impact AI development in the EU?**

GDPR (Regulation (EU) 2016/679) imposes several key requirements that significantly shape AI development in the European Union:

Lawful, fair, and transparent processing (Art. 5): AI systems using personal data must process it fairly and provide transparency about how decisions are made.
Data minimisation and purpose limitation (Art. 5): Only necessary personal data can be collected and used; repurposing data for AI training without a compatible legal basis is restricted.
Right to explanation for automated decisions (Art. 22 + Recital 71): When fully automated decisions with legal or similarly significant effects are made, individuals have the right to obtain “meaningful information about the logic involved” → drives demand for explainable AI.
Data protection by design and by default (Art. 25): Privacy must be built into AI systems from the outset (privacy-by-design), influencing model architectures and training pipelines.
Data Protection Impact Assessments (DPIA) (Art. 35): High-risk AI projects (e.g., large-scale profiling, biometric systems) require mandatory DPIAs before deployment.
Accountability and documentation (Art. 5(2), Art. 30): Controllers must demonstrate compliance, pushing companies to maintain detailed records of training data provenance, model versions, and bias testing.
High fines (up to €20 million or 4% of global annual turnover): Creates strong economic incentives for compliance.

In practice, GDPR has accelerated the development of privacy-enhancing technologies (federated learning, differential privacy), increased scrutiny of training datasets, and made fully black-box models riskier in regulated contexts.