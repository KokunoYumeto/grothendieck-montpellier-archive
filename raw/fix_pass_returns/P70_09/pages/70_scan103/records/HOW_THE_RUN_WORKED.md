# How the run worked: P70_09_70_103

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_09_70_103

Page: cote 70, scan 103. Written by tools/done.py from out/progress.log, 2026-12-01 18:44:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:39:23 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=13
2026-12-01 18:40:35 UTC  CROP  P01 P01_c01.jpg scan_box=306,42,490,168 size=700x479
2026-12-01 18:40:36 UTC  CROP  P02 P02_c01.jpg scan_box=438,175,563,285 size=700x616
2026-12-01 18:40:36 UTC  CROP  P02 P02_c02.jpg scan_box=776,176,1078,283 size=700x248
2026-12-01 18:40:37 UTC  CROP  P03 P03_c01.jpg scan_box=350,467,483,618 size=617x700
2026-12-01 18:40:38 UTC  CROP  P04 P04_c01.jpg scan_box=1032,703,1482,856 size=700x238
2026-12-01 18:40:39 UTC  CROP  P05 P05_c01.jpg scan_box=1115,882,1315,1017 size=700x472
2026-12-01 18:40:39 UTC  CROP  P06 P06_c01.jpg scan_box=1050,1064,1284,1168 size=700x311
2026-12-01 18:40:40 UTC  CROP  P07 P07_c01.jpg scan_box=1314,1056,1617,1165 size=700x252
2026-12-01 18:40:41 UTC  CROP  P08 P08_c01.jpg scan_box=1309,1256,1677,1368 size=700x213
2026-12-01 18:40:41 UTC  CROP  P10 P10_c01.jpg scan_box=425,1843,523,1970 size=540x700
2026-12-01 18:40:42 UTC  CROP  P10 P10_c02.jpg scan_box=599,1891,902,1979 size=700x203
2026-12-01 18:40:42 UTC  CROP  P13 P13_c01.jpg scan_box=1055,2131,1536,2202 size=700x103
2026-12-01 18:40:42 UTC  CROP  P13 P13_c02.jpg scan_box=296,2229,831,2352 size=700x161
2026-12-01 18:40:43 UTC  CROP  P13 P13_c03.jpg scan_box=772,2225,1263,2351 size=700x180
2026-12-01 18:40:43 UTC  CROP  P13 P13_c04.jpg scan_box=1124,2225,1663,2354 size=700x168
2026-12-01 18:42:01 UTC  READINGS  places=10 letters=20 seen_sha256=df86db39dda0c41f47ffe1321f053ebf1d61d16b50297252453b9a6d499ace7e
2026-12-01 18:44:01 UTC  APPLY  places=10 changed=3 page_sha256=145a2c34b8c18994c1ef246bec06ed3755e953781f4c8a42fcfc83c29f8e6ac4 answers_sha256=f7ec8c4fbd744f05f89cdca8699b0d740e22843a165c39c39f4101772afb7d91 unknown_commands=0
2026-12-01 18:44:02 UTC  DONE  all conditions hold
```
