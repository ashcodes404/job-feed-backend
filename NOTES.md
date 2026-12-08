# Notes
- Broke: `min_years` took the last number ("0-2 yrs" -> 2), city aliases and dedupe were case-sensitive, and `fresher_feed` deduped before filtering, so a senior post could hide a fresher one with the same company/title/city.
- Changed: lowest number wins; city lookup and dedupe key are case-insensitive (dedupe also uses the normalized city); filter freshers before dedupe. Fresher feed went from 132 to 176 posts. All 3 original tests pass, unedited.
- Added: `search()` (reuses `clean`/`fresher_feed`, ignores case, extra spaces and city aliases, newest first), `GET /jobs?city=&q=` in Flask (`app.py`), 5 tests in `tests/test_search.py`.
- Data checked: no missing fields or stray spaces in jobs.json; real mess was city case/spelling, UPPERCASE titles, and 25 reposts with `?utm_source=feed`.
- Threw away: deduping by URL alone; it matches the reposts exactly but breaks the "company + title + city" rule in the docstring.
- Trade-off: same company/title/city with different URLs (e.g. J001/J271) still collapse to the first one seen in the file.
- Not done: the frontend track. Missing-field handling (data has none). "Navi Mumbai" -> "Mumbai" alias kept as given.
- Not tested: gunicorn locally (it does not run on Windows); I only used Flask's dev server. No tests for app.py itself.
