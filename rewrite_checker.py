#!/usr/bin/env python3
"""Diagnose a rewrite-by-audience instruction before you send it to an AI.

A rewrite instruction ("書き分け") fails in predictable ways: the audience
is unnamed, the purpose is unstated, length and tone are left to guesswork,
facts that must survive the rewrite are not listed, and the output format
is open. This single-file checker flags each missing piece and says what
to specify instead. No dependencies.

Usage:
    python3 rewrite_checker.py "your rewrite instruction"
    python3 rewrite_checker.py --file instruction.txt

Exit code 1 means missing pieces were found.
"""

import argparse
import re
import sys

# Each check: (label, patterns that count as specified, what to add)
CHECKS = [
    (
        "audience （読み手）",
        [r"向け", r"読者", r"相手", r"audience", r"reader", r"for (beginners|experts|managers|customers)"],
        "Name who will read the rewrite (e.g. 初心者向け / for managers).",
    ),
    (
        "purpose （目的）",
        [r"目的", r"ため", r"ゴール", r"purpose", r"goal", r"so that"],
        "State what the rewrite should achieve (e.g. 購入を促すため).",
    ),
    (
        "length （長さ）",
        [r"\d+\s*(字|文字|words?|chars?)", r"短く", r"要約", r"length", r"brief"],
        "Give a target length (e.g. 300字以内 / under 100 words).",
    ),
    (
        "tone （文体・トーン）",
        [r"丁寧", r"カジュアル", r"フォーマル", r"敬語", r"tone", r"formal", r"casual", r"friendly"],
        "Specify tone or register (e.g. 丁寧語で / casual tone).",
    ),
    (
        "must-keep facts （残す情報）",
        [r"残す", r"保持", r"変えない", r"そのまま", r"keep", r"preserve", r"must include"],
        "List facts, numbers, or names that must survive the rewrite.",
    ),
    (
        "output format （出力形式）",
        [r"見出し", r"箇条書き", r"表", r"形式", r"format", r"heading", r"bullet", r"markdown"],
        "Fix the output shape (e.g. 見出し＋箇条書き / markdown table).",
    ),
]


def diagnose(text):
    findings = []
    for label, patterns, advice in CHECKS:
        if not any(re.search(p, text, re.IGNORECASE) for p in patterns):
            findings.append((label, advice))
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("text", nargs="?", help="instruction text to check")
    parser.add_argument("--file", help="read instruction text from this file")
    args = parser.parse_args(argv)

    if args.file:
        with open(args.file, encoding="utf-8") as fh:
            text = fh.read()
    elif args.text:
        text = args.text
    else:
        parser.error("give instruction text or --file")

    findings = diagnose(text)
    if not findings:
        print("OK: audience, purpose, length, tone, must-keep facts, and format are all specified.")
        return 0
    for label, advice in findings:
        print(f"MISSING {label}: {advice}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
