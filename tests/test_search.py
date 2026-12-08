from jobfeed.feed import load, search

JOBS = [
    {"company": "Acme", "title": "Data Analyst", "city": "PUNE", "experience": "0-2 yrs", "posted_on": "2026-11-01", "url": "u/1"},
    {"company": "Acme", "title": "DATA ANALYST", "city": "pune", "experience": "0-2 yrs", "posted_on": "2026-11-01", "url": "u/1?utm_source=feed"},
    {"company": "Beta", "title": "Senior Analyst", "city": "Pune", "experience": "5+ years", "posted_on": "2026-11-05", "url": "u/2"},
    {"company": "Kite", "title": "Business Analyst", "city": "bangalore", "experience": "Fresher", "posted_on": "2026-11-09", "url": "u/3"},
    {"company": "Orbit", "title": "Marketing Intern", "city": "Pune", "experience": "Internship", "posted_on": "2026-11-20", "url": "u/4"},
]

def test_city_and_query_ignore_case_spaces_and_duplicates():
    res = search(JOBS, city="  pune ", role_contains=" ANALYST ")
    assert [j["company"] for j in res] == ["Acme"]

def test_city_alias_matches_both_spellings():
    assert [j["company"] for j in search(JOBS, city="Bengaluru")] == ["Kite"]
    assert [j["company"] for j in search(JOBS, city="Bangalore")] == ["Kite"]

def test_newest_first_and_fresher_only_default():
    assert [j["posted_on"] for j in search(JOBS)] == ["2026-11-20", "2026-11-09", "2026-11-01"]
    assert "Beta" in [j["company"] for j in search(JOBS, fresher_only=False)]

def test_no_match_returns_empty_list():
    assert search(JOBS, city="Atlantis") == []

def test_real_data_pune_analyst():
    res = search(load(), city="Pune", role_contains="analyst")
    assert res and all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in res)
    assert len({(j["company"], j["title"].lower()) for j in res}) == len(res)
