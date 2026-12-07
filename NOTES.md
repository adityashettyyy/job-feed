# NOTES

**What broke:** 3 things in feed.py. min_years was reading the last number in the range, so "0-2 yrs" counted as 2 and got rejected. City aliases only matched in exact case ("Bangalore" failed, "bangalore" worked). And dedupe compared exact strings, so "DATA ANALYST" in "pune" didn't match "Data Analyst" in "Pune". pytest also couldn't import jobfeed at first, so I added pytest.ini.
**What I changed:** min_years now takes the first number. City lookup lowercases first. Dedupe compares lowercased company/title and the normalized city.
**Extra bug I found:** the tests passed but fresher_feed still lost posts. It deduped before filtering, and the dedupe key ignores experience, so a "5+ years" post could knock out a "Fresher" post with the same company/title/city. Counted 164 before, 176 after filtering first.
**Added:** search() in feed.py and GET /jobs?city=&q= with Flask. Returns a JSON list, newest first. Wrote a few extra tests.
**Threw away:** I thought about deduping on URL too (some have utm params) but company+title+city already catches those.
**Not done:** frontend track, I picked backend only. Live at [https://job-feed-n4hi.onrender.com/jobs?city=Pune&q=analyst](https://job-feed-n4hi.onrender.com/jobs?city=Pune&q=analyst) (free tier, first hit after idle can take ~30s). Only tested by hand and with pytest, no load testing.
