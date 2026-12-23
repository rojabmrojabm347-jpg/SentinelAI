# Project Proposal

## Title
**SentinelAI: An Intelligent Multilingual Phishing and Cyber Threat Detection Assistant Using Prompt Engineering, Retrieval-Augmented Generation, and Explainable AI**

## Abstract
Phishing and social-engineering messages attempt to manipulate recipients into revealing sensitive information, transferring money, or visiting deceptive websites. This project proposes SentinelAI, an educational assistant for analysing suspicious message text. The proposed system combines a conventional machine-learning classifier with large-language-model prompting and retrieval-augmented generation to produce structured, evidence-based explanations and safe-action recommendations. The research component evaluates zero-shot, few-shot, structured-output, and retrieval-grounded prompts; investigates multilingual performance for English, Kannada, and Hindi where suitable labelled data is available; and tests resistance to prompt injection embedded in submitted messages. Performance will be measured using class-wise precision, recall, macro-F1, false-negative rate, latency, invalid-output rate, and human-rated explanation quality. The project will report limitations, dataset provenance, and reproducible experimental settings. The current repository contains a transparent rule-based baseline and a small interface; the ML, LLM, RAG, and multilingual modules are planned extensions and must be implemented and evaluated before being claimed as completed.

## Problem statement
Users receive messages that may impersonate banks, delivery services, government agencies, employers, or familiar contacts. Existing basic filters may provide a label without explaining the observable warning signs or may perform inconsistently across languages and changing scam patterns. There is a need for an educational tool that provides cautious, interpretable analysis and is tested against adversarial prompt manipulation.

## Aim
To design and evaluate an explainable, multilingual, prompt-engineering-assisted system for suspicious-message analysis.

## Objectives
1. Review current phishing detection, multilingual NLP, LLM prompting, RAG, and prompt injection literature.
2. Select lawful, licensed, documented datasets and define consistent labels.
3. Implement a baseline ML classifier and compare it with prompt-based LLM approaches.
4. Generate concise explanations linked to message spans and, where applicable, retrieved source material.
5. Evaluate English, Kannada, and Hindi only where the dataset supports reliable labels and language coverage.
6. Test prompt injection and malformed-input handling.
7. Build a simple web interface and API.
8. Report reproducible results, failure cases, and limitations.

## Scope
**In scope:** user-pasted text, message-level indicators, classification experiments, structured explanations, prompt comparisons, RAG over trusted educational resources, and a local web prototype.

**Out of scope for the initial project:** automatic inbox access, live URL crawling, attachment detonation, endpoint protection, automatic blocking, law-enforcement attribution, and guaranteed fraud verification.

## Proposed modules
1. Input and validation.
2. Text cleaning and language identification.
3. Baseline ML classifier.
4. Prompt strategy manager.
5. Optional LLM inference.
6. RAG retrieval and source display.
7. Explainability and evidence extraction.
8. Evaluation dashboard.
9. History and privacy controls.

## Expected outcomes
- Reproducible baseline and experiment scripts.
- A working local prototype.
- A documented dataset and evaluation protocol.
- Comparative results for selected prompt variants.
- A research-paper draft based on actual findings.

## Success criteria
Success is defined by working modules, reproducible experiments, transparent error analysis, and clear limitations—not by a preselected accuracy target. All reported scores must come from held-out data and be traceable to a script and dataset version.
