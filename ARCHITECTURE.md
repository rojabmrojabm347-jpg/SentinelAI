# System Architecture

## Proposed architecture

```mermaid
flowchart TD
    A[User pastes message] --> B[Input validation and privacy notice]
    B --> C[Language identification]
    C --> D[Text preprocessing]
    D --> E[Baseline ML classifier]
    D --> F[Prompt strategy manager]
    F --> G[LLM analysis - optional]
    H[Cybersecurity knowledge base] --> I[Retriever]
    I --> G
    E --> J[Evidence and prediction fusion]
    G --> J
    J --> K[Explanation and uncertainty checks]
    K --> L[Structured result API]
    L --> M[Web dashboard]
    N[Evaluation dataset] --> O[Offline evaluation pipeline]
    O --> E
    O --> F
```

## Data flow
1. User enters text and selects a language.
2. The API validates length and format.
3. The language module estimates language; user selection is retained as metadata.
4. The baseline classifier produces a prediction and measurable features.
5. Optional prompt variants ask an LLM for structured evidence analysis.
6. Optional RAG retrieves relevant trusted guidance. Retrieved text is treated as untrusted data.
7. A validation layer checks JSON structure and evidence spans.
8. The interface displays risk category, indicators, uncertainty, and safe actions.

## Design principles
- Keep the ML prediction and LLM explanation separate in stored records.
- Never let an LLM output silently overwrite a measured ML result.
- Use explicit abstention when evidence is insufficient.
- Preserve source IDs for RAG citations.
- Log model, prompt, dataset, and configuration versions for reproducibility.
- Minimise retention of user-submitted text.

## Suggested future folder layout

```text
SentinelAI/
├── backend/
│   ├── main.py
│   ├── services/
│   │   ├── classifier.py
│   │   ├── llm_service.py
│   │   ├── rag_service.py
│   │   └── explanation.py
│   └── schemas/
├── frontend/
├── prompts/
├── data/
│   ├── raw/          # do not commit private/restricted datasets
│   ├── processed/
│   └── sample/
├── notebooks/
├── experiments/
├── tests/
├── docs/
└── README.md
```

## Trust boundaries
- User-submitted messages are untrusted.
- Retrieved documents are untrusted.
- LLM output is untrusted until schema-validated.
- External URLs are not fetched in the starter.
- API keys and private datasets must remain outside Git.
