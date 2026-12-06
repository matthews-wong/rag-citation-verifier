# rag-citation-verifier

A small check for RAG answers. Given the chunks that were retrieved and the
answer text, it reports citations that point at nothing, quoted spans that do
not appear in the cited chunk, and sentences that carry no citation.

Pure standard-library Python, no model and no network.

## Why

An answer that cites `[runbook:3]` looks grounded whether or not chunk 3 says
what the answer claims. A cheap lexical check catches the common failures
before a human has to.
