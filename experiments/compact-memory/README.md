# Compact memory

Data and programs for [Fitting a person and their memories into 4,000 to 8,000 tokens](../../docs/research/COMPACT_MEMORY.md).

```
python experiments/compact-memory/validate.py experiments/compact-memory/data/*.json
python experiments/compact-memory/coverage.py TOKENIZER.json --e5 E5_FOLDER experiments/compact-memory/data/*.json
python experiments/compact-memory/answer.py MODEL.gguf E5_FOLDER OUT.jsonl by_meaning    # a local model, slow
python experiments/compact-memory/report.py OUT.jsonl TOKENIZER.json E5_FOLDER
```

| File | Purpose |
|---|---|
| `data/dev-*.json` | Two histories of 30 conversations, for developing methods |
| `DATA_FORMAT.md`, `validate.py` | Format, question types and the check |
| `coverage.py` | Share of needed information that fits. No language model |
| `coverage-dev.md`, `coverage-heldout.md` | Its full output for the development and the held-out histories |
| `results/` | Every question, answer and mark of the local model |
| `meaning.py`, `one_byte.py` | Embedding search on this machine, and the test of storing it in one byte per number |
| `local_model.py`, `answer.py`, `report.py` | Answers from a small local model, and their score |

Nothing here calls a paid service. The tokenizer, embedding model and language model are downloaded separately and are not in this repository.
