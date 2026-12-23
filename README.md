# SentinelAI
### AI-Powered Multilingual Phishing and Cyber Threat Detection Assistant

SentinelAI is an academic prototype that explores how machine learning, prompt engineering, retrieval-augmented generation (RAG), and explainable AI can support the analysis of suspicious messages.

> **Important:** This repository is a research/learning prototype. It is not a replacement for email security products, antivirus software, browser protection, or professional security advice. A risk label is an estimate, not proof that a message is safe or malicious.

## Project at a glance

- **Academic area:** AIML / Prompt Engineering / Cybersecurity
- **Primary task:** Analyse user-submitted message text for phishing and social-engineering indicators.
- **Proposed research focus:** Compare prompt strategies and assess robustness, multilingual performance, and explanation quality.
- **Initial runnable version:** FastAPI backend + small browser interface + transparent rule-based baseline.
- **Planned extensions:** Trained ML classifier, LLM integration, RAG with citations, Kannada/Hindi evaluation, SHAP explanations.

## Problem statement

People receive deceptive messages through email, SMS, and messaging platforms. Such messages may create urgency, impersonate trusted organisations, request credentials or payments, or direct people to suspicious links. A useful educational assistant should identify warning signs and explain them in understandable language. It should also be evaluated systematically rather than relying on impressive-looking AI output.

## Objectives

1. Build a working message-analysis prototype.
2. Identify observable warning signs such as credential requests, urgent payment requests, impersonation cues, and suspicious link patterns.
3. Return a structured result with a risk category, evidence, limitations, and recommended safe actions.
4. Compare zero-shot, few-shot, structured-output, and retrieval-grounded prompts under a controlled evaluation.
5. Evaluate English, Kannada, and Hindi inputs only when a suitable labelled dataset and reliable language handling are available.
6. Test resistance to prompt injection embedded in the submitted message.
7. Publish reproducible experimental methods and honest results.

## What is included now

| Path | Purpose |
|---|---|
| `backend/main.py` | FastAPI API with transparent heuristic baseline |
| `frontend/index.html` | Minimal browser interface |
| `prompts/system_prompt.md` | Safe analysis prompt template |
| `prompts/experiment_prompts.md` | Prompt variants for experiments |
| `data/sample/messages.jsonl` | Small synthetic examples for demonstrations only |
| `docs/PROJECT_PROPOSAL.md` | Abstract, problem, objectives, scope and methodology |
| `docs/ARCHITECTURE.md` | System architecture and data flow |
| `docs/DATASET_AND_ETHICS.md` | Dataset selection, privacy and evaluation guidance |
| `docs/RESEARCH_PLAN.md` | Research questions, experiment design and paper outline |
| `docs/ROADMAP.md` | Phased development plan |

## Quick start

### 1. Requirements
- Python 3.10 or later
- pip
- A modern web browser

### 2. Install

```bash
git clone https://github.com/YOUR-USERNAME/SentinelAI.git
cd SentinelAI
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt**
```cmd
.venv\Scripts\activate.bat
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Run the API

```bash
uvicorn backend.main:app --reload
```

Open:
- Browser app: http://127.0.0.1:8000/
- API documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

### 4. Run tests

```bash
pytest
```

## API example

`POST /analyze`

```json
{
  "message": "Your bank account will be blocked. Verify your password immediately at http://example.invalid",
  "language": "en"
}
```

The API returns a category, risk level, warning indicators, recommended actions, and a notice that the result is not a guarantee.

## Project workflow

1. User submits text.
2. Input validation limits size and accepted fields.
3. Baseline detector identifies transparent warning indicators.
4. A structured analysis is returned.
5. In later phases, a trained ML model and optional LLM/RAG layer can add independently evaluated signals.
6. The system should distinguish model predictions from retrieved evidence and never claim a URL is safe merely because no warning was found.

## Research contribution (proposed, not yet proven)

The project will investigate a **Robust Multilingual Prompt Evaluation Framework** for phishing-message analysis. The contribution will be assessed through controlled experiments:

- Prompt strategy comparison.
- English/Kannada/Hindi performance, subject to data quality.
- With-RAG versus without-RAG explanation quality.
- Prompt-injection robustness.
- ML-only versus LLM-only versus hybrid comparison.

Do not claim novelty or superior performance until a literature review and experiments support it. Do not invent metrics.

## Limitations

- The included detector is a simple educational heuristic, not a trained or validated phishing classifier.
- It does not visit, resolve, or scan URLs.
- It does not inspect attachments, headers, sender authentication, or website content.
- The sample records are synthetic and must not be used to claim real-world accuracy.
- Kannada and Hindi support are planned evaluation targets, not a validated feature in this starter.
- LLM and RAG integrations are intentionally not configured; add them only after selecting a provider, reviewing its privacy terms, and protecting API keys.

## Safety and privacy

- Do not paste real passwords, OTPs, bank details, private messages, or confidential company data.
- Never automatically open suspicious links or attachments.
- Treat submitted text and retrieved documents as untrusted data.
- Keep API keys in environment variables; never commit `.env` files.
- See `SECURITY.md` and `docs/DATASET_AND_ETHICS.md`.

## Suggested GitHub topics

`prompt-engineering` `cybersecurity` `phishing-detection` `machine-learning` `explainable-ai` `rag` `fastapi` `multilingual-nlp`

## Academic use

This repository provides a starting point, not a completed research result. Students should document their own implementation, dataset licences, model versions, experiments, limitations, and contributions. See `CITATION.cff` and `docs/RESEARCH_PLAN.md`.
