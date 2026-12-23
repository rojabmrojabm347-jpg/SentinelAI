# Dataset, Privacy, and Ethics Guide

## Dataset selection checklist
Before using a dataset, record:
- Official dataset name and source URL.
- Dataset version and download date.
- Licence and permitted research/commercial use.
- Label definitions and class distribution.
- Language coverage.
- Whether messages contain personal data.
- Preprocessing and deduplication steps.
- Train/validation/test split method.

Potential starting points to investigate (verify access, licence, labels, and suitability yourself):
- UCI Machine Learning Repository: https://archive.ics.uci.edu/
- Hugging Face Datasets: https://huggingface.co/datasets
- Kaggle datasets: https://www.kaggle.com/datasets
- PhishTank data: https://phishtank.org/ (primarily URL-related; check current terms)
- Google Safe Browsing documentation: https://developers.google.com/safe-browsing (review API terms and scope)

Do not assume every dataset is free for every use. Do not scrape private messages or collect messages from classmates without informed consent and institutional approval where required.

## Data leakage prevention
- Deduplicate near-identical messages before splitting.
- Split by source, campaign, or time where possible, not only random rows.
- Keep test examples out of few-shot prompt examples.
- Do not tune thresholds or prompts on the final test set.
- Report class imbalance and per-class metrics.

## Multilingual evaluation
- Do not translate English test messages and treat them as authentic Kannada/Hindi data.
- Use native-language examples with reliable labels where possible.
- Have competent speakers review translations and explanations.
- Report per-language results and sample sizes.
- If the data is insufficient, state that multilingual performance is not yet validated.

## Privacy
- Do not collect passwords, OTPs, CVVs, bank account details, or unnecessary personal identifiers.
- Redact personal data from research examples.
- Do not store raw user messages by default.
- If retaining data for a study, define consent, access controls, retention period, deletion procedure, and institutional requirements.
- Check third-party model-provider data handling before sending any text to an API.

## Safe use
- Never automatically open suspicious links.
- Do not execute attachments or code from messages.
- Do not present a low-risk score as proof of safety.
- Provide safe, non-alarmist next steps.
- Avoid naming a sender or organisation as a criminal without verified evidence.
