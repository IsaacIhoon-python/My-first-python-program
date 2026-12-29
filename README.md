# Clever Stories (Mad Libs)

A beginner-friendly Python CLI game that collects words from the user and builds a humorous story using formatted strings (`f-strings`).

## Run Locally

```bash
python3 clever_stories.py
```

## Fixes Made

- Fixed a bug where the `verb` variable was overwritten three times, causing only the last verb to appear in every blank.
- Stripped leading/trailing whitespace from inputs and wrapped execution in `main()`.
