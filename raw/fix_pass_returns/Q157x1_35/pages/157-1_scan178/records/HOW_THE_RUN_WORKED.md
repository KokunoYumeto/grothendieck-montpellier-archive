# How the run worked: Q157x1_35_157-1_178

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_35_157-1_178

Page: cote 157-1, scan 178. Written by tools/done.py from out/progress.log, 2026-12-03 18:26:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:18:24 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=33
2026-12-03 18:19:40 UTC  CROP  P06 P06_c01.jpg scan_box=417,693,593,809 size=700x461
2026-12-03 18:19:40 UTC  CROP  P07 P07_c01.jpg scan_box=687,836,801,895 size=700x362
2026-12-03 18:19:40 UTC  CROP  P10 P10_c01.jpg scan_box=1292,1040,1601,1146 size=700x240
2026-12-03 18:19:40 UTC  CROP  P14 P14_c01.jpg scan_box=929,1375,1060,1460 size=700x454
2026-12-03 18:19:40 UTC  CROP  P16 P16_c01.jpg scan_box=793,1525,960,1603 size=700x327
2026-12-03 18:19:40 UTC  CROP  P17 P17_c01.jpg scan_box=1098,1493,1169,1567 size=672x700
2026-12-03 18:19:40 UTC  CROP  P23 P23_c01.jpg scan_box=781,1779,1072,1890 size=700x267 on=G04
2026-12-03 18:19:41 UTC  CROP  P26 P26_c01.jpg scan_box=675,2060,921,2155 size=700x270
2026-12-03 18:19:41 UTC  CROP  P29 P29_c01.jpg scan_box=586,2208,707,2308 size=700x579
2026-12-03 18:19:41 UTC  CROP  P30 P30_c01.jpg scan_box=696,2193,847,2281 size=700x408
2026-12-03 18:19:41 UTC  CROP  P34 P34_c01.jpg scan_box=39,701,307,1009 size=609x700 on=page.jpg
2026-12-03 18:19:41 UTC  CROP  P35 P35_c01.jpg scan_box=47,952,434,1455 size=539x700 on=page.jpg
2026-12-03 18:19:41 UTC  CROP  P35 P35_c02.jpg scan_box=279,713,654,1029 size=700x590 on=page.jpg
2026-12-03 18:19:41 UTC  CROP  P36 P36_c01.jpg scan_box=34,1390,249,1736 size=435x700
2026-12-03 18:19:42 UTC  CROP  P38 P38_c01.jpg scan_box=517,2258,1069,2350 size=700x117 on=G04
2026-12-03 18:19:42 UTC  CROP  P38 P38_c02.jpg scan_box=1062,2235,1666,2345 size=700x127 on=G04
2026-12-03 18:21:59 UTC  READINGS  places=14 letters=14 seen_sha256=599b3a84b330916d45c6c9025c9e5291f65f52ef2cbb42d070d319a62a37c9ef
2026-12-03 18:23:56 UTC  CROP  P04 P04_c01.jpg scan_box=1355,393,1524,493 size=700x414
2026-12-03 18:23:56 UTC  CROP  X01 X01_c01.jpg scan_box=571,853,646,899 size=700x429 on=G02
2026-12-03 18:26:00 UTC  APPLY  places=14 changed=12 page_sha256=1d475b9df624401f7c7ba79a79e34cfc05331f7bf3b6a06229d587ac2a96bf66 answers_sha256=99bbe9f27488b2ea9c9f46f30563214e4c91ada795a66526fa80e37f87e38080 unknown_commands=0
2026-12-03 18:26:00 UTC  DONE  all conditions hold
```
