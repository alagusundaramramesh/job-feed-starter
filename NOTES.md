# Notes

**What broke:**
- `min_years` took `nums[-1]` instead of `nums[0]`, excluding ranges like `0-2 yrs` from the fresher feed.
- `normalize_city` looked up `CITY_ALIASES` without `.lower()`, and `dedupe` used case-sensitive keys.

**What changed:**
- Fixed `normalize_city`, `min_years`, and `dedupe` in `jobfeed/feed.py`, and added `search(...)` sorted newest first.
- Added a Flask `GET /jobs` endpoint (`api/jobs.py`) and a mobile-first `index.html` with city filter and search box.
- Threw away any frontend framework/build step in favor of vanilla HTML/JS for simplicity.
