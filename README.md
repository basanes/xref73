# xref73

Typed, scored and explained Bible cross-references for the 73-book Catholic canon
(Eastern Orthodox books optional), visualised as a Chris Harrison-style arc diagram.

> **Status:** scaffold only. Every pipeline stage is a stub.

## Quick start

```bash
uv sync                              # create .venv and uv.lock
make test                            # pytest + coverage, network disabled
make all                             # data -> build -> evaluate -> figures (stubs)
uv run pre-commit install            # enable git hooks
uv run pre-commit run --all-files
```

## Layout

| Path | Purpose |
| --- | --- |
| `src/xref73/` | Package: `versification`, `texts`, `sources`, `rules`, `ai`, `merge`, `evaluation`, `viz` |
| `data/raw`, `data/interim`, `data/processed` | Pipeline data (git-ignored) |
| `data/external`, `data/annotations` | Tracked third-party (redistributable only) and hand-curated data |
| `config/`, `prompts/` | Pipeline configuration and AI prompt templates |
| `tests/` | `unit`, `golden`, `fixtures`, `integration` |
| `docs/decisions/` | Architecture decision records |
| `reports/` | `figures` and `metrics` outputs |

## Licences

- Code: MIT, see `LICENSE`.
- Data products: CC BY 4.0, subject to upstream terms, see `LICENSE-DATA`.
