# rag-citation-verifier

A small check for RAG answers. Given the chunks that were retrieved and the
answer text, it reports citations that point at nothing, quoted spans that do
not appear in the cited chunk, and sentences that carry no citation.

Pure standard-library Python, no model and no network.

## Why

An answer that cites `[runbook:3]` looks grounded whether or not chunk 3 says
what the answer claims. A cheap lexical check catches the common failures
before a human has to.

## Usage

```python
from citecheck import verify

chunks = {"rb:1": "Run systemctl restart api, then check the logs."}
answer = 'Restart with "systemctl restart api" [rb:1].'
print(verify(answer, chunks))  # [] means nothing was flagged
```

Citations use the form `[doc-id:chunk-number]`. Each issue has a `kind`:

| kind | meaning |
| --- | --- |
| `unknown_citation` | the cited key is not among the retrieved chunks |
| `quote_not_found` | a `"quoted span"` is in none of the chunks cited in that sentence |
| `uncited_claim` | a sentence of four or more words has no citation |

Quote matching ignores case and punctuation. Retrieved text is only compared
against, never interpreted, so instructions inside a chunk have no effect.

## Limits

This is a lexical check. It cannot tell whether a cited chunk supports a
paraphrased claim, only that quotes and citation keys are real.

## Validate

```
make validate
```

Runs the unit tests and `scripts/check.py`, which scores the verifier on the
7 hand-written cases in `fixtures/cases.json`. Those are fixtures, not
measurements of real model output.
