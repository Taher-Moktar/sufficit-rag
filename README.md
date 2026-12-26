# sufficit-rag

A RAG project I'm building on my own, started in October 2026.

The idea: before answering a question, check if the documents actually contain enough information to answer it. For each condition the answer depends on, the system should say if the evidence is found, partial or missing, and give the page. If something is missing it should say so, not make up an answer.

I'm testing it on French scholarship rules (the 2026-2027 Bulletin officiel circular), because a wrong answer there can really mislead a student.

## Where it is now

- [x] PDF extraction, with the page number kept for each page and the BO footer removed
- [ ] chunking (keeping page numbers)
- [ ] retrieval
- [ ] sufficiency check per condition
- [ ] evaluation set

The output of each step is saved as JSONL so I can open it and check it by hand.

To see the extraction step without installing anything, open [notebooks/extraction_demo.ipynb](notebooks/extraction_demo.ipynb).

## Run

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"

sufficit-extract    # reads data/raw/*.pdf, writes data/processed/*.jsonl
pytest
```

## Folders

```
src/sufficit/     code
tests/
data/raw/         PDFs
data/processed/   extraction output (not in git)
notebooks/        quick tests
```
