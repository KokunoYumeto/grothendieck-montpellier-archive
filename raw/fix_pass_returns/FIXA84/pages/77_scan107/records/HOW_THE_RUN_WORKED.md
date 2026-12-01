# How the run worked: FIXA84_77_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA84_77_107

Page: cote 77, scan 107. Written by tools/done.py from out/progress.log, 2026-12-01 15:32:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:02:13 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=0
2026-12-01 11:04:37 UTC  CROP  P02 P02_c01.jpg scan_box=582,170,684,249 size=700x542
2026-12-01 11:04:39 UTC  CROP  P03 P03_c01.jpg scan_box=461,224,683,355 size=700x413
2026-12-01 11:04:46 UTC  CROP  P03 P03_c02.jpg scan_box=924,173,1226,299 size=700x292
2026-12-01 11:04:51 UTC  CROP  P04 P04_c01.jpg scan_box=729,448,889,560 size=700x490
2026-12-01 11:04:56 UTC  CROP  P06 P06_c01.jpg scan_box=1236,475,1405,534 size=700x244
2026-12-01 11:05:01 UTC  CROP  P07 P07_c01.jpg scan_box=558,697,873,857 size=700x356 on=page.jpg
2026-12-01 11:05:06 UTC  CROP  P08 P08_c01.jpg scan_box=633,1024,809,1176 size=700x605 on=page.jpg
2026-12-01 11:05:13 UTC  CROP  P08 P08_c02.jpg scan_box=844,1008,1152,1195 size=700x425 on=page.jpg
2026-12-01 11:05:15 UTC  CROP  P09 P09_c01.jpg scan_box=646,1634,793,1739 size=700x500
2026-12-01 11:05:21 UTC  CROP  P09 P09_c02.jpg scan_box=943,1627,1068,1745 size=700x661
2026-12-01 11:05:23 UTC  CROP  P09 P09_c03.jpg scan_box=697,1512,995,1654 size=700x334
2026-12-01 11:05:27 UTC  CROP  P09 P09_c04.jpg scan_box=763,1685,965,1770 size=700x295
2026-12-01 11:05:30 UTC  CROP  P10 P10_c01.jpg scan_box=538,1956,1216,2112 size=700x161 on=page.jpg
2026-12-01 11:06:13 UTC  READINGS  places=10 letters=13 seen_sha256=08097eae3eb0a71cd0a53838cfc9af6dbc7eda877684e5071c054ff8ed0d0f59
2026-12-01 11:07:02 UTC  APPLY  places=10 changed=3 page_sha256=799058e9c97871cf86f2f56c86032ed65a4e30bb3a9644c819463bf08f31395c answers_sha256=38c7de7c4c5ffddc8ef8e04369d8d5a2492f495484971d3492d7ba643d7cd8a3 unknown_commands=0
2026-12-01 11:07:24 UTC  DONE  all conditions hold
2026-12-01 15:32:28 UTC  DONE  all conditions hold
```
