# NOTES

1. **What broke:** min_years read the last number in the range, so "0-2 yrs" counted as 2 and got rejected.
2. **Also broke:** city aliases only matched in exact case ("bangalore" worked, "Bangalore" failed), and dedupe compared exact strings, so "DATA ANALYST" in "pune" didn't match "Data Analyst" in "Pune". pytest also couldn't import jobfeed at first.
3. **What I changed:** min_years takes the first number. City lookup lowercases first. Dedupe compares lowercased company/title and the normalized city. Added pytest.ini.
4. **Extra bug I found:** tests passed but fresher_feed still lost posts. It deduped before filtering, and the dedupe key ignores experience, so a "5+ years" post could knock out a "Fresher" post with the same company/title/city. 164 before, 176 after filtering first.
5. **Added:** search() in feed.py and GET /jobs?city=&q= with Flask. Returns a JSON list, newest first. Wrote a few extra tests.
6. **Threw away:** deduping on URL too (some have utm params). company+title+city already catches those.
7. **Not done:** frontend track, I picked backend only. Only tested by hand and with pytest, no load testing.
8. **Live at:** <https://job-feed-n4hi.onrender.com/jobs?city=Pune&q=analyst> (free tier, first hit after idle can take ~30s).
