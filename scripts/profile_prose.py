#!/usr/bin/env python3
"""Report descriptive prose signals without making authorship claims."""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from collections import Counter
from pathlib import Path


WORD_RE = re.compile(r"\b[\w’'-]+\b", re.UNICODE)
SENTENCE_RE = re.compile(r"(?<=[.!?])(?:[\"'”’)]*)\s+(?=[A-Z0-9\"'“‘(])")
FENCE_RE = re.compile(r"```.*?```|~~~.*?~~~", re.DOTALL)
LINK_TARGET_RE = re.compile(r"\]\([^)]*\)")
HEADING_RE = re.compile(r"(?m)^\s{0,3}#{1,6}\s+")
LIST_MARKER_RE = re.compile(r"(?m)^\s*(?:[-+*]|\d+[.)])\s+")


def prose_only(text: str) -> str:
    """Remove common Markdown structures that would distort prose counts."""
    text = FENCE_RE.sub(" ", text)
    text = LINK_TARGET_RE.sub("]", text)
    text = HEADING_RE.sub("", text)
    text = LIST_MARKER_RE.sub("", text)
    return text


def sentence_words(text: str) -> list[list[str]]:
    parts = [part.strip() for part in SENTENCE_RE.split(text) if part.strip()]
    return [WORD_RE.findall(part) for part in parts if WORD_RE.search(part)]


def repeated_openings(sentences: list[list[str]], width: int = 2) -> dict[str, int]:
    openings = Counter(
        " ".join(word.lower() for word in sentence[:width])
        for sentence in sentences
        if len(sentence) >= width
    )
    return dict(sorted((key, count) for key, count in openings.items() if count > 1))


def analyse(text: str, label: str) -> dict[str, object]:
    cleaned = prose_only(text)
    sentences = sentence_words(cleaned)
    lengths = [len(sentence) for sentence in sentences]
    words = [word.lower() for sentence in sentences for word in sentence]
    paragraphs = [
        paragraph.strip()
        for paragraph in re.split(r"\n\s*\n", cleaned)
        if WORD_RE.search(paragraph)
    ]
    paragraph_lengths = [len(WORD_RE.findall(paragraph)) for paragraph in paragraphs]

    mean = statistics.fmean(lengths) if lengths else 0.0
    stdev = statistics.pstdev(lengths) if len(lengths) > 1 else 0.0
    unique_ratio = len(set(words)) / len(words) if words else 0.0

    return {
        "label": label,
        "words": len(words),
        "sentences": len(sentences),
        "paragraphs": len(paragraphs),
        "sentence_words": {
            "mean": round(mean, 2),
            "median": round(statistics.median(lengths), 2) if lengths else 0.0,
            "minimum": min(lengths, default=0),
            "maximum": max(lengths, default=0),
            "standard_deviation": round(stdev, 2),
            "coefficient_of_variation": round(stdev / mean, 3) if mean else 0.0,
        },
        "paragraph_words": {
            "mean": round(statistics.fmean(paragraph_lengths), 2)
            if paragraph_lengths
            else 0.0,
            "minimum": min(paragraph_lengths, default=0),
            "maximum": max(paragraph_lengths, default=0),
        },
        "short_sentence_ratio": round(
            sum(length <= 7 for length in lengths) / len(lengths), 3
        )
        if lengths
        else 0.0,
        "long_sentence_ratio": round(
            sum(length >= 25 for length in lengths) / len(lengths), 3
        )
        if lengths
        else 0.0,
        "unique_word_ratio": round(unique_ratio, 3),
        "repeated_two_word_openings": repeated_openings(sentences),
        "punctuation": {
            "em_dashes": text.count("—"),
            "semicolons": text.count(";"),
            "parenthetical_pairs": min(text.count("("), text.count(")")),
            "questions": text.count("?"),
        },
    }


def read_input(path: str | None) -> tuple[str, str]:
    if path is None or path == "-":
        return sys.stdin.read(), "stdin"
    source = Path(path)
    return source.read_text(encoding="utf-8"), str(source)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Describe cadence and repetition in prose. This is not an AI detector."
    )
    parser.add_argument("files", nargs="*", help="UTF-8 text files; omit to read stdin")
    parser.add_argument("--json", action="store_true", help="emit JSON")
    args = parser.parse_args()

    inputs = args.files or [None]
    reports = [analyse(*read_input(path)) for path in inputs]

    if args.json:
        print(json.dumps(reports, indent=2, ensure_ascii=False))
    else:
        for index, report in enumerate(reports):
            if index:
                print()
            print(report["label"])
            print(
                f"  {report['words']} words, {report['sentences']} sentences, "
                f"{report['paragraphs']} paragraphs"
            )
            sentence = report["sentence_words"]
            print(
                "  sentence length: "
                f"mean {sentence['mean']}, median {sentence['median']}, "
                f"range {sentence['minimum']}–{sentence['maximum']}, "
                f"CV {sentence['coefficient_of_variation']}"
            )
            openings = report["repeated_two_word_openings"]
            print(f"  repeated two-word openings: {openings or 'none'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
