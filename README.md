# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## Search API

Run the API from this directory with `python -m jobfeed.api` (default: `http://127.0.0.1:8000`).
`GET /jobs?city=Pune&q=analyst` returns fresher job posts as JSON, sorted newest first.
