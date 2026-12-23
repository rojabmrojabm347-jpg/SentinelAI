# Development Roadmap

## Phase 1 — Define and review
- Finalise problem statement and label taxonomy.
- Review recent peer-reviewed phishing, LLM prompting, RAG, multilingual NLP, and prompt injection papers.
- Prepare a literature comparison table.

**Deliverable:** approved proposal and research gap.

## Phase 2 — Dataset and baseline
- Select licensed datasets.
- Clean, deduplicate, inspect labels and language distribution.
- Create leakage-resistant train/validation/test splits.
- Train TF-IDF + Logistic Regression baseline.

**Deliverable:** reproducible baseline and metrics.

## Phase 3 — Prompt experiments
- Implement zero-shot, few-shot, role/context and structured-output prompts.
- Validate JSON outputs.
- Log model versions, settings, prompt versions and cost.

**Deliverable:** prompt comparison report.

## Phase 4 — Explainability and RAG
- Link explanations to exact message spans.
- Build a small curated knowledge base from reliable public cybersecurity guidance.
- Add retrieval source IDs and citations.
- Evaluate unsupported-claim rate.

**Deliverable:** evidence-grounded explanations.

## Phase 5 — Multilingual and robustness testing
- Add genuine labelled Kannada and Hindi data if available.
- Evaluate each language separately.
- Create benign and adversarial prompt-injection test cases.
- Measure failure rates.

**Deliverable:** multilingual and robustness evaluation.

## Phase 6 — Application integration
- Add model and prompt services behind FastAPI.
- Build dashboard and evaluation view.
- Add privacy controls and safe error handling.

**Deliverable:** working demo.

## Phase 7 — Final academic outputs
- Re-run experiments from a clean environment.
- Freeze dataset and code versions.
- Prepare report, presentation, demo script and paper draft.
- Ask project guide to review research claims and publication venue.

**Deliverable:** reproducible project submission.
