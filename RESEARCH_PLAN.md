# Research Plan

## Proposed research title
**Evaluating Prompt Robustness and Evidence-Grounded Explanations for Multilingual Phishing Message Analysis**

## Research questions
- RQ1: How do zero-shot, few-shot, role-based, and structured-output prompts compare on the same phishing-message benchmark?
- RQ2: How does performance vary by language when evaluated on genuinely labelled English, Kannada, and Hindi examples?
- RQ3: Does RAG improve factual grounding and human-rated explanation quality?
- RQ4: How often do embedded prompt-injection instructions cause unsafe or incorrect outputs?
- RQ5: How does a hybrid ML + LLM approach compare with ML-only and LLM-only baselines?

## Hypotheses (to test, not assume)
- H1: Structured-output prompts may reduce malformed responses.
- H2: Few-shot prompts may improve some classes but may also overfit to example patterns.
- H3: RAG may improve source-grounded explanations when retrieved sources are relevant and reliable.
- H4: Explicit untrusted-input handling may reduce successful prompt-injection attempts, but will not eliminate them.

## Baselines
1. Majority-class baseline.
2. TF-IDF + Logistic Regression or Linear SVM.
3. LLM zero-shot.
4. LLM few-shot.
5. LLM structured-output.
6. LLM + RAG.
7. Hybrid classifier + LLM explanation.

## Metrics
- Accuracy (include, but do not rely on it alone).
- Per-class precision, recall, and F1.
- Macro-F1.
- Confusion matrix.
- False-negative rate for phishing class.
- Invalid JSON / schema failure rate.
- Prompt-injection attack success rate under a defined rubric.
- Median and 95th-percentile latency.
- Cost or token usage.
- Human-rated explanation faithfulness and usefulness.

## Experiment controls
- Fixed dataset split and label definitions.
- Same model version and decoding settings for prompt comparisons.
- Few-shot examples from training data only.
- Separate development and final test sets.
- Multiple runs for stochastic models.
- Record model/provider version, prompt hash, parameters, date, and failures.
- Report confidence intervals where feasible.
- Use blinded human review for explanation quality if resources allow.

## Error analysis
Review false negatives, false positives, language-specific failures, benign urgency, legitimate links, shortened URLs, impersonation, and prompt-injection examples. Record examples only when licence and privacy conditions permit.

## Publication outline
1. Abstract
2. Introduction
3. Related Work
4. Problem Definition
5. Dataset and Preprocessing
6. Proposed Architecture
7. Prompt Strategies
8. Experimental Setup
9. Results
10. Error Analysis and Discussion
11. Limitations, Ethics, and Threats to Validity
12. Conclusion and Future Work
13. References

## Publication integrity
- Do not fabricate results, citations, dataset sizes, or novelty claims.
- Verify every reference from the original publisher or repository.
- Follow the target journal/conference template and plagiarism policy.
- Confirm authorship and contribution statements with the project team and guide.
- A mini project does not guarantee publication; acceptance depends on novelty, method quality, evidence, and venue standards.
