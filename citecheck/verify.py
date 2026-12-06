"""Check an answer's citations against the chunks that were retrieved."""

import re
from dataclasses import dataclass

from .citations import parse_answer

ISSUE_UNKNOWN_CITATION = "unknown_citation"
ISSUE_QUOTE_NOT_FOUND = "quote_not_found"
ISSUE_UNCITED_CLAIM = "uncited_claim"

_NON_WORD_RE = re.compile(r"[^\w]+")


@dataclass(frozen=True)
class Issue:
    kind: str
    detail: str


def _normalize(text: str) -> str:
    return _NON_WORD_RE.sub(" ", text.lower()).strip()


def verify(answer: str, chunks: dict[str, str]) -> list[Issue]:
    """`chunks` maps "doc:n" keys to chunk text. Retrieved text is only
    compared against, never interpreted."""
    normalized = {key: _normalize(text) for key, text in chunks.items()}
    issues: list[Issue] = []
    for sentence in parse_answer(answer):
        known = []
        for citation in sentence.citations:
            if citation.key in normalized:
                known.append(citation.key)
            else:
                issues.append(Issue(ISSUE_UNKNOWN_CITATION, citation.key))
        if not sentence.citations and sentence.is_claim:
            issues.append(Issue(ISSUE_UNCITED_CLAIM, sentence.text))
        for quote in sentence.quotes:
            needle = _normalize(quote)
            if known and not any(needle in normalized[key] for key in known):
                issues.append(Issue(ISSUE_QUOTE_NOT_FOUND, quote))
    return issues
