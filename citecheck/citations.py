"""Extract citations, quoted spans and sentences from answer text."""

import re
from dataclasses import dataclass

CITATION_RE = re.compile(r"\[([\w.-]+):(\d+)\]")
QUOTE_RE = re.compile(r'"([^"]+)"')
SENTENCE_END_RE = re.compile(r"(?<=[.!?])\s+")
MIN_CLAIM_WORDS = 4  # shorter fragments ("Yes.", "See below.") need no source


@dataclass(frozen=True)
class Citation:
    doc_id: str
    chunk: int

    @property
    def key(self) -> str:
        return f"{self.doc_id}:{self.chunk}"


@dataclass(frozen=True)
class Sentence:
    text: str
    citations: tuple[Citation, ...]
    quotes: tuple[str, ...]

    @property
    def is_claim(self) -> bool:
        body = CITATION_RE.sub("", self.text)
        return len(body.split()) >= MIN_CLAIM_WORDS


def parse_answer(answer: str) -> list[Sentence]:
    sentences = []
    for raw in SENTENCE_END_RE.split(answer.strip()):
        if not raw:
            continue
        citations = tuple(Citation(d, int(c)) for d, c in CITATION_RE.findall(raw))
        quotes = tuple(QUOTE_RE.findall(CITATION_RE.sub("", raw)))
        sentences.append(Sentence(raw, citations, quotes))
    return sentences
