#!/usr/bin/env python3
"""
Interactive Terminal Quiz for AI, LLM & RAG Notes (Zero Dependencies!).

Usage:
    python3 quiz/quiz_cli.py                 # Quick 8-question mixed quiz
    python3 quiz/quiz_cli.py --all           # Full 24-question exam
    python3 quiz/quiz_cli.py --topic rag     # Filter by topic keyword (foundations, rag, grounding, eval)
    python3 quiz/quiz_cli.py --check         # Validate quiz bank integrity (non-interactive)
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import random
import sys
from typing import Any, Dict, List

QUIZ_FILE = Path(__file__).resolve().parent / "questions.json"
LETTERS = ["A", "B", "C", "D"]


def load_questions() -> List[Dict[str, Any]]:
    data = json.loads(QUIZ_FILE.read_text(encoding="utf-8"))
    if not isinstance(data, list) or not data:
        raise ValueError("questions.json must contain a non-empty list.")
    for idx, q in enumerate(data, start=1):
        if not q.get("question") or not isinstance(q.get("options"), list) or len(q["options"]) != 4:
            raise ValueError(f"Question #{idx} is malformed.")
        if not isinstance(q.get("answer"), int) or not 0 <= q["answer"] < 4:
            raise ValueError(f"Question #{idx} has invalid answer index.")
        if not q.get("explanation"):
            raise ValueError(f"Question #{idx} is missing an explanation.")
    return data


def select_questions(bank: List[Dict[str, Any]], *, topic: str = "", run_all: bool = False, count: int = 8) -> List[Dict[str, Any]]:
    if topic:
        needle = topic.strip().lower()
        filtered = [q for q in bank if needle in q["topic"].lower() or needle in q["chapter"].lower()]
        if not filtered:
            available = sorted({q["topic"] for q in bank})
            raise SystemExit(f"No questions matched '{topic}'. Available topics: {', '.join(available)}")
        random.shuffle(filtered)
        return filtered if run_all else filtered[:count]
    if run_all:
        deck = list(bank)
        random.shuffle(deck)
        return deck
    # Balanced quick quiz: 2 per topic
    topics = list(dict.fromkeys(q["topic"] for q in bank))
    deck: List[Dict[str, Any]] = []
    per_topic = max(1, count // max(1, len(topics)))
    for t in topics:
        qs = [q for q in bank if q["topic"] == t]
        random.shuffle(qs)
        deck.extend(qs[:per_topic])
    random.shuffle(deck)
    return deck[:count]


def run_quiz(deck: List[Dict[str, Any]]) -> None:
    print("=" * 72)
    print(f"  AI, LLM & RAG Knowledge Quiz  ({len(deck)} Questions)")
    print("  Type A, B, C, or D (or Q to quit)")
    print("=" * 72)

    score = 0
    topic_stats: Dict[str, List[int]] = {}
    missed: List[Dict[str, Any]] = []

    for i, q in enumerate(deck, start=1):
        print(f"\n[{i}/{len(deck)}] {q['topic']} ({q['difficulty']})")
        print(f"Q: {q['question']}\n")
        for letter, opt in zip(LETTERS, q["options"]):
            print(f"  {letter}) {opt}")

        while True:
            try:
                raw = input("\nYour answer (A/B/C/D or Q): ").strip().upper()
            except (EOFError, KeyboardInterrupt):
                print("\nQuiz exited.")
                return
            if raw == "Q":
                print("\nQuiz exited early.")
                return
            if raw in LETTERS:
                choice = LETTERS.index(raw)
                break
            print("Please enter A, B, C, or D.")

        st = topic_stats.setdefault(q["topic"], [0, 0])
        st[1] += 1
        if choice == q["answer"]:
            score += 1
            st[0] += 1
            print(f"\n  [CORRECT] {q['explanation']}")
        else:
            missed.append(q)
            right = LETTERS[q["answer"]]
            print(f"\n  [NOT QUITE] Correct answer: {right}) {q['options'][q['answer']]}")
            print(f"  Why: {q['explanation']}")
            print(f"  Review chapter: {q['chapter']}")

    pct = round((score / max(1, len(deck))) * 100)
    print("\n" + "=" * 72)
    print(f"  FINAL SCORE: {score}/{len(deck)} ({pct}%)")
    print("-" * 72)
    for topic, (ok, total) in topic_stats.items():
        print(f"  - {topic:<34} {ok}/{total} ({round(ok / total * 100)}%)")
    if missed:
        chapters = sorted({q["chapter"] for q in missed})
        print("\n  Suggested chapters to review:")
        for ch in chapters:
            print(f"    * {ch}")
    else:
        print("\n  Perfect score! You're interview-ready on these topics.")
    print("=" * 72)


def main() -> int:
    parser = argparse.ArgumentParser(description="Interactive AI, LLM & RAG Knowledge Quiz")
    parser.add_argument("--all", action="store_true", help="Run all 24 questions")
    parser.add_argument("--topic", default="", help="Filter by topic keyword (e.g., foundations, rag, eval)")
    parser.add_argument("--count", type=int, default=8, help="Number of questions for quick mode (default: 8)")
    parser.add_argument("--check", action="store_true", help="Validate questions.json and exit")
    args = parser.parse_args()

    bank = load_questions()
    if args.check:
        topics = sorted({q["topic"] for q in bank})
        print(f"Quiz bank OK: {len(bank)} questions across {len(topics)} topics ({', '.join(topics)})")
        return 0

    deck = select_questions(bank, topic=args.topic, run_all=args.all, count=args.count)
    run_quiz(deck)
    return 0


if __name__ == "__main__":
    sys.exit(main())
