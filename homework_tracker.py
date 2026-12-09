#!/usr/bin/env python3
"""Homework Tracker — track assignments, due dates and priorities.

Usage:
    python3 homework_tracker.py                                   # demo report
    python3 homework_tracker.py --add "Maths worksheet" --subject Maths \
        --due 2026-12-12 --priority high
"""

import argparse
from datetime import date, datetime


class HomeworkTracker:
    """In-memory homework list with due-date and priority handling."""

    def __init__(self):
        self.tasks = []  # each: {title, subject, due (date), priority, done}

    def add(self, title, subject, due, priority="medium"):
        if priority not in ("low", "medium", "high"):
            raise ValueError("Priority must be low, medium or high.")
        self.tasks.append({"title": title, "subject": subject,
                           "due": due, "priority": priority, "done": False})

    def complete(self, title):
        for task in self.tasks:
            if task["title"].lower() == title.lower():
                task["done"] = True
                return True
        return False

    def pending(self):
        return [t for t in self.tasks if not t["done"]]

    def overdue(self, today=None):
        today = today or date.today()
        return [t for t in self.pending() if t["due"] < today]

    def due_today(self, today=None):
        today = today or date.today()
        return [t for t in self.pending() if t["due"] == today]

    def sorted_pending(self):
        """Pending tasks: most urgent first (overdue/high priority, earliest due)."""
        rank = {"high": 0, "medium": 1, "low": 2}
        return sorted(self.pending(),
                      key=lambda t: (rank[t["priority"]], t["due"]))


def parse_date(text):
    return datetime.strptime(text, "%Y-%m-%d").date()


def format_tasks(tasks, today=None):
    today = today or date.today()
    if not tasks:
        return "  (none)"
    lines = []
    for task in tasks:
        days = (task["due"] - today).days
        when = "today" if days == 0 else ("overdue" if days < 0 else f"in {days} day(s)")
        mark = "[x]" if task["done"] else "[ ]"
        lines.append(f"  {mark} {task['title']} ({task['subject']}) — "
                     f"due {task['due'].isoformat()} ({when}), {task['priority']} priority")
    return "\n".join(lines)


def demo_tracker():
    tracker = HomeworkTracker()
    today = date.today()
    from datetime import timedelta
    tracker.add("Maths worksheet Ch. 7", "Maths", today + timedelta(days=1), "high")
    tracker.add("Biology diagram — cell", "Biology", today, "medium")
    tracker.add("English essay draft", "English", today + timedelta(days=4), "medium")
    tracker.add("History map work", "History", today - timedelta(days=1), "low")
    tracker.add("Physics numericals", "Physics", today + timedelta(days=2), "high")
    tracker.complete("History map work")
    return tracker


def main():
    parser = argparse.ArgumentParser(description="Track homework assignments.")
    parser.add_argument("--add", help="Title of the homework to add")
    parser.add_argument("--subject", default="General")
    parser.add_argument("--due", help="Due date as YYYY-MM-DD")
    parser.add_argument("--priority", choices=["low", "medium", "high"], default="medium")
    args = parser.parse_args()

    tracker = demo_tracker()
    if args.add:
        if not args.due:
            parser.error("--due is required with --add")
        tracker.add(args.add, args.subject, parse_date(args.due), args.priority)
        print(f"Added: {args.add} ({args.subject}), due {args.due}, {args.priority} priority.\n")

    today = date.today()
    print("Homework Tracker")
    print("=" * 60)
    print("Pending (most urgent first):")
    print(format_tasks(tracker.sorted_pending(), today))
    print(f"\nOverdue: {len(tracker.overdue(today))}  |  Due today: {len(tracker.due_today(today))}"
          f"  |  Total pending: {len(tracker.pending())}")


if __name__ == "__main__":
    main()
