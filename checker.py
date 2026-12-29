#!/usr/bin/env python3
"""Flag vague words in AI instructions and say what to specify instead."""
import sys

VAGUE = {
    "適宜": "誰が・いつ・どの条件で決めるか",
    "なるべく": "上限・優先順位",
    "しっかり": "合格条件の数値",
    "早めに": "期限の日時",
    "適切に": "合格条件",
    "いい感じに": "完成形の例",
    "appropriately": "who decides, when, and by what condition",
    "as needed": "the trigger condition",
    "properly": "the acceptance criteria",
    "soon": "the deadline",
    "good quality": "the measurable quality bar",
    "etc": "the full list, or say the list is exhaustive",
}

def check(text):
    hits = []
    low = text.lower()
    for word, fix in VAGUE.items():
        start = 0
        while True:
            i = low.find(word.lower(), start)
            if i < 0:
                break
            hits.append((i, word, fix))
            start = i + len(word)
    return sorted(hits)

def main(argv):
    if len(argv) > 1 and argv[1] == "--file":
        text = open(argv[2], encoding="utf-8").read()
    elif len(argv) > 1:
        text = " ".join(argv[1:])
    else:
        text = sys.stdin.read()
    hits = check(text)
    for i, word, fix in hits:
        print(f"{i}: {word!r} -> specify: {fix}")
    if hits:
        print(f"{len(hits)} vague expression(s) found.")
        return 1
    print("No vague expressions found.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
