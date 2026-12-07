from jobfeed.feed import load, search, fresher_feed, min_years, normalize_city
from app import create_app

JOBS = load("data/jobs.json")

def test_min_years_variants():
    assert [min_years(x) for x in ["0 to 1 year", "Fresher", "Internship", "2+ years", "n/a"]] == [0, 0, 0, 2, None]

def test_normalize_city_variants():
    assert [normalize_city(c) for c in [" gurgaon ", "NAVI MUMBAI", "delhi", "Remote"]] == ["Gurugram", "Mumbai", "New Delhi", "Remote"]

def test_search_city_alias_and_query():
    r = search(JOBS, city="bangalore", role_contains="ANALYST")
    assert r and all(j["city"] == "Bengaluru" and "analyst" in j["title"].lower() for j in r)

def test_sorted_newest_first():
    dates = [j["posted_on"] for j in search(JOBS)]
    assert dates == sorted(dates, reverse=True)

def test_fresher_only_flag():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))

def test_filter_before_dedupe_keeps_fresher_posts():
    ids = {j["id"] for j in fresher_feed(JOBS)}
    assert {"J272", "J125", "J223", "J110"} <= ids

def test_no_mutation():
    before = [dict(j) for j in JOBS]
    search(JOBS, city="pune")
    assert JOBS == before

def test_unknown_city_empty():
    assert search(JOBS, city="Atlantis") == []

def test_http_endpoint():
    c = create_app().test_client()
    r = c.get("/jobs?city=Pune&q=analyst")
    assert r.status_code == 200
    data = r.get_json()
    assert isinstance(data, list) and all(j["city"] == "Pune" for j in data)
    assert c.get("/jobs?fresher=false").get_json() != c.get("/jobs").get_json()