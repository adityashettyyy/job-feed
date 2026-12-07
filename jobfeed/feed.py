"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join(city.split())
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def _norm(text):
    return " ".join(text.split()).lower()

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (_norm(j["company"]), _norm(j["title"]), normalize_city(j["city"]).lower())
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def _clean(job):
    return dict(job, city=normalize_city(job["city"]))

def fresher_feed(jobs):
    return dedupe([_clean(j) for j in jobs if is_fresher(j)])

def search(jobs, city=None, role_contains=None, fresher_only=True):
    if fresher_only:
        cleaned = fresher_feed(jobs)
    else:
        cleaned = (dedupe([_clean(j) for j in jobs if is_fresher(j)])
                   + dedupe([_clean(j) for j in jobs if not is_fresher(j)]))
    if city and city.strip():
        want = normalize_city(city)
        cleaned = [j for j in cleaned if j["city"] == want]
    if role_contains and role_contains.strip():
        q = _norm(role_contains)
        cleaned = [j for j in cleaned if q in _norm(j["title"])]
    return sorted(cleaned, key=lambda j: (j["posted_on"], j["id"]), reverse=True)