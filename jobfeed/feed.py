"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (j["company"].strip().lower(), j["title"].strip().lower(), normalize_city(j["city"]))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def clean(jobs):
    """Dedupe and give every post a standard city name."""
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]

def fresher_feed(jobs):
    # Filter first: a senior post with the same company/title/city must not hide a fresher post.
    return clean([j for j in jobs if is_fresher(j)])

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter by city (any case/alias) and title text (any case). Newest first."""
    pool = fresher_feed(jobs) if fresher_only else clean(jobs)
    if city and city.strip():
        pool = [j for j in pool if j["city"] == normalize_city(city)]
    if role_contains and role_contains.strip():
        q = role_contains.strip().lower()
        pool = [j for j in pool if q in j["title"].lower()]
    return sorted(pool, key=lambda j: j["posted_on"], reverse=True)
