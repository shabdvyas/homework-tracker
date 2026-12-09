# Homework Tracker

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Track homework assignments, due dates and priorities — so nothing is ever forgotten or left to the last minute.

## Features

- Add homework with subject, due date and priority (low / medium / high)
- Pending tasks sorted most urgent first (priority, then due date)
- Overdue and due-today counts at a glance
- Mark tasks complete
- Clear `[ ]` / `[x]` checklist display

## How to Run

```bash
python3 homework_tracker.py
python3 homework_tracker.py --add "Maths worksheet" --subject Maths --due 2026-12-12 --priority high
```

## Example Output

```
Homework Tracker
============================================================
Pending (most urgent first):
  [ ] Maths worksheet Ch. 7 (Maths) — due 2026-12-08 (in 1 day(s)), high priority
  [ ] Physics numericals (Physics) — due 2026-12-09 (in 2 day(s)), high priority
  [ ] Biology diagram — cell (Biology) — due 2026-12-07 (today), medium priority
  [ ] English essay draft (English) — due 2026-12-11 (in 4 day(s)), medium priority

Overdue: 0  |  Due today: 1  |  Total pending: 4
```

## Author

**Shabd Vyas** — Junior AI Engineer
