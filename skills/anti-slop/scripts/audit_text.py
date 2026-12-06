from __future__ import annotations

import argparse
import re
import statistics
import sys
from pathlib import Path

BANNED_PHRASES = (
    # Indonesian formal / AI tells
    r"di era digital saat ini",
    r"dalam dunia yang terus berkembang",
    r"tak dapat dipungkiri",
    r"tidak dapat dipungkiri",
    r"penting untuk dicatat",
    r"perlu digarisbawahi",
    r"kesimpulannya",
    r"sebagai kesimpulan",
    r"dengan demikian",
    r"oleh karena itu",
    r"selain itu",
    r"tentu,\s*berikut adalah",
    r"semoga membantu",
    r"secara signifikan",
    r"solusi inovatif",
    r"mengoptimalkan",
    r"komprehensif",
    r"holistik",
    # English formal / AI tells
    r"in today'?s fast-paced world",
    r"in the ever-evolving",
    r"it'?s important to note",
    r"needless to say",
    r"at the end of the day",
    r"in conclusion",
    r"moreover",
    r"furthermore",
    r"additionally",
    r"consequently",
    r"i'?d be happy to help",
    r"great question",
    r"game-changer",
    r"delve",
    r"tapestry",
    r"leverage",
    r"elevate",
    r"seamless",
    r"robust",
)

CONTRAST_CRUTCHES = (
    re.compile(r"\bbukan (?:hanya|sekadar|cuma)\b[^.!?]{1,80}\b(?:melainkan|tapi|tetapi)\b", re.IGNORECASE),
    re.compile(r"\bnot (?:just|only|merely)\b[^.!?]{1,80}\b(?:but(?: also)?|it'?s)\b", re.IGNORECASE),
)

BANNED_PATTERN = re.compile(r"\b(?:" + "|".join(BANNED_PHRASES) + r")\b", re.IGNORECASE)
SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+|\n+")


def audit_text(text: str) -> list[str]:
    issues: list[str] = []
    prose = re.sub(r"```[\s\S]*?```", "", text)
    prose = re.sub(r"`[^`\n]+`", "", prose)
    sentences = [s.strip() for s in SENTENCE_SPLIT.split(prose) if len(s.strip().split()) >= 2]

    for idx, sentence in enumerate(sentences, start=1):
        if "\u2014" in sentence:
            issues.append(f"Sentence {idx}: em-dash detected; use commas, periods, or parentheses")
        for match in BANNED_PATTERN.finditer(sentence):
            issues.append(f"Sentence {idx}: banned AI/formal phrase '{match.group(0)}'")
        for pattern in CONTRAST_CRUTCHES:
            if pattern.search(sentence):
                issues.append(f"Sentence {idx}: contrast crutch pattern ('not just X, it's Y' / 'bukan hanya X, tapi Y')")

    if len(sentences) >= 4:
        lengths = [len(s.split()) for s in sentences]
        stdev = statistics.pstdev(lengths)
        if stdev < 3.0:
            issues.append(
                f"Low sentence burstiness (stdev={stdev:.2f} words across {len(sentences)} sentences). Mix short and long sentences."
            )

        openers = [re.sub(r"^[^a-zA-Z0-9]+", "", s.split()[0]).lower() for s in sentences]
        streak = 1
        for i in range(1, len(openers)):
            streak = streak + 1 if openers[i] and openers[i] == openers[i - 1] else 1
            if streak >= 3:
                issues.append(f"Sentence {i + 1}: repeated opener '{openers[i]}' 3+ times in a row")
                break

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit text for AI-slop phrases and robotic cadence.")
    parser.add_argument("file", nargs="?", help="Path to text/markdown file. Reads stdin if omitted.")
    args = parser.parse_args()

    if args.file:
        path = Path(args.file)
        if not path.is_file():
            print(f"File not found: {path}", file=sys.stderr)
            return 2
        content = path.read_text(encoding="utf-8")
    else:
        content = sys.stdin.read()

    issues = audit_text(content)
    if not issues:
        print("PASS: no AI-slop patterns detected.")
        return 0

    for item in issues:
        print(f"FAIL: {item}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
