# How the run worked: FIXA09_43_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA09_43_042

Page: cote 43, scan 42. Written by tools/done.py from out/progress.log, 2026-12-01 10:44:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:06:43 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=0
2026-12-01 10:07:15 UTC  CROP  P01 P01_c01.jpg scan_box=586,217,1139,373 size=700x197 on=page
2026-12-01 10:07:15 UTC  CROP  P01 P01_c02.jpg scan_box=1131,285,1490,385 size=700x195 on=page
2026-12-01 10:07:15 UTC  CROP  P02 P02_c01.jpg scan_box=647,666,1135,785 size=700x171 on=page
2026-12-01 10:07:15 UTC  CROP  P02 P02_c02.jpg scan_box=834,769,1299,880 size=700x167 on=page
2026-12-01 10:07:15 UTC  CROP  P02 P02_c03.jpg scan_box=1283,777,1558,868 size=700x232 on=page
2026-12-01 10:07:15 UTC  CROP  P02 P02_c04.jpg scan_box=598,860,1413,1051 size=700x164 on=page
2026-12-01 10:07:15 UTC  CROP  P03 P03_c01.jpg scan_box=346,1051,720,1158 size=700x200 on=page
2026-12-01 10:07:16 UTC  CROP  P03 P03_c02.jpg scan_box=689,1123,1204,1280 size=700x213 on=page
2026-12-01 10:07:16 UTC  CROP  P03 P03_c03.jpg scan_box=262,1310,941,1444 size=700x138 on=page
2026-12-01 10:07:16 UTC  CROP  P03 P03_c04.jpg scan_box=632,1451,1029,1733 size=700x497 on=page
2026-12-01 10:07:16 UTC  CROP  P04 P04_c01.jpg scan_box=57,1481,442,1691 size=700x382 on=page
2026-12-01 10:07:16 UTC  CROP  P04 P04_c02.jpg scan_box=163,1702,773,1882 size=700x207 on=page
2026-12-01 10:07:16 UTC  CROP  P04 P04_c03.jpg scan_box=727,1691,1204,1874 size=700x269 on=page
2026-12-01 10:07:16 UTC  CROP  P04 P04_c04.jpg scan_box=674,1881,1265,2065 size=700x218 on=page
2026-12-01 10:07:16 UTC  CROP  P05 P05_c01.jpg scan_box=68,1889,442,2099 size=700x393 on=page
2026-12-01 10:09:39 UTC  READINGS  places=5 letters=10 seen_sha256=4cbbfa42e361a3aa993331455ee829f485cb904ae7f6874aceed64db7037ed63
2026-12-01 10:10:35 UTC  APPLY  places=5 changed=4 page_sha256=08e567a1896f7d87848e5297e32e14de389ab122c6829ba15f92076bbeefe8df answers_sha256=eda0ea84634c2b7c0aa98f0372970d5fcdaa9f3b163a490e505c12d250fcf4d5 unknown_commands=0
2026-12-01 10:10:55 UTC  DONE  all conditions hold
2026-12-01 10:44:08 UTC  DONE  all conditions hold
```
