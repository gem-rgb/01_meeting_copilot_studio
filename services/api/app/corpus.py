from __future__ import annotations

import hashlib
from dataclasses import dataclass, asdict
from pathlib import Path


@dataclass(frozen=True)
class CorpusSnapshot:
    name: str
    size_bytes: int
    mebibytes: float
    sample_bytes: int
    fingerprint: str


def corpus_path() -> Path:
    return Path(__file__).resolve().parents[3] / "data" / "meeting_corpus.bin"


def _sample_fingerprint(path: Path, sample_size: int = 65_536) -> tuple[int, str]:
    size = path.stat().st_size
    with path.open("rb") as handle:
        head = handle.read(min(sample_size, size))
        if size > sample_size:
            handle.seek(max(0, size - sample_size))
        tail = handle.read(min(sample_size, size))

    digest = hashlib.sha256(head + tail).hexdigest()
    return len(head) + len(tail), digest[:16]


def build_corpus_snapshot() -> CorpusSnapshot:
    path = corpus_path()
    size = path.stat().st_size
    sample_bytes, fingerprint = _sample_fingerprint(path)
    return CorpusSnapshot(
        name=path.name,
        size_bytes=size,
        mebibytes=round(size / 1_048_576, 1),
        sample_bytes=sample_bytes,
        fingerprint=fingerprint,
    )


def corpus_payload() -> dict[str, object]:
    return asdict(build_corpus_snapshot())
