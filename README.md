# ACE Recovery

Hacknovate 8.0 · Healthcare prototype for tracking recovery at home.

Run `python3 app.py` and open http://127.0.0.1:8000. Python 3.9+ with the standard library is enough. No external services or keys are needed.

## Demo walkthrough

1. Complete the daily check-in. Six fictional days are preloaded. Switch between mood, energy and pain to compare self-reported scores. Each metric uses a 1–5 scale. Higher pain means more discomfort.
2. Mark plan items complete and review history. Editing today's check-in replaces that day's scores.
3. Log a completed hemodialysis or peritoneal dialysis session with a date and duration. Multiple sessions can share a date. Edit a session to correct the rolling seven-day total. Older entries remain in the log.

## Boundaries

Use fictional values only. This demo stores entries in unencrypted browser local storage on the current origin. Clear site data to reset. There are no accounts, clinical monitoring, treatment recommendations or automatic alerts. The checklist is illustrative. Session totals are descriptive and cannot assess treatment adequacy.

## Verify

With the server running, install Python Playwright with `python3 -m pip install playwright` and run `python3 test_demo.py` on Linux with Chromium at /usr/bin/chromium. The tests use isolated browser profiles at mobile and desktop widths.
