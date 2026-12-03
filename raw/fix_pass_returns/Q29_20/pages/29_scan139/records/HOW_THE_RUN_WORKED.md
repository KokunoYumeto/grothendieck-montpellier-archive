# How the run worked: Q29_20_29_139

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_20_29_139

Page: cote 29, scan 139. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:08:46 UTC  PLACES  places=13 pictures=4 his=5 placed_by_map=21
2026-12-03 15:09:58 UTC  CROP  P02 P02_c01.jpg scan_box=826,58,1048,178 size=700x378
2026-12-03 15:09:58 UTC  CROP  P04 P04_c01.jpg scan_box=401,380,975,488 size=700x132
2026-12-03 15:09:58 UTC  CROP  P06 P06_c01.jpg scan_box=777,504,1061,615 size=700x274
2026-12-03 15:09:58 UTC  CROP  P09 P09_c01.jpg scan_box=290,749,557,867 size=700x309
2026-12-03 15:09:58 UTC  CROP  P10 P10_c01.jpg scan_box=1005,892,1237,982 size=700x272
2026-12-03 15:09:59 UTC  CROP  P12 P12_c01.jpg scan_box=1179,1107,1556,1192 size=700x158
2026-12-03 15:09:59 UTC  CROP  P12 P12_c02.jpg scan_box=1443,1085,1657,1192 size=700x350 on=page.jpg
2026-12-03 15:09:59 UTC  CROP  P14 P14_c01.jpg scan_box=1131,1219,1429,1359 size=700x329
2026-12-03 15:09:59 UTC  CROP  P14 P14_c02.jpg scan_box=1306,1178,1431,1235 size=700x319
2026-12-03 15:10:00 UTC  CROP  P15 P15_c01.jpg scan_box=1176,1394,1366,1450 size=700x206
2026-12-03 15:10:00 UTC  CROP  P16 P16_c01.jpg scan_box=894,1501,1183,1585 size=700x203
2026-12-03 15:10:00 UTC  CROP  P18 P18_c01.jpg scan_box=355,1603,764,1704 size=700x173
2026-12-03 15:10:00 UTC  CROP  P20 P20_c01.jpg scan_box=903,1794,1086,1884 size=700x344
2026-12-03 15:10:01 UTC  CROP  P20 P20_c02.jpg scan_box=920,1994,1086,2092 size=700x413
2026-12-03 15:10:01 UTC  CROP  P21 P21_c01.jpg scan_box=1454,1769,1660,1865 size=700x326
2026-12-03 15:10:01 UTC  CROP  P22 P22_c01.jpg scan_box=11,575,251,827 size=667x700 on=page.jpg
2026-12-03 15:11:17 UTC  READINGS  places=13 letters=24 seen_sha256=cfc3d0db5da784faad66b9fda0120475eae43d3096a0dc5a277bf3ffd6aba708
2026-12-03 15:12:52 UTC  CROP  P02 P02_c02.jpg scan_box=845,67,912,131 size=700x669
2026-12-03 15:14:12 UTC  APPLY  places=13 changed=9 page_sha256=3d0019bc14b6ccb26acbeee05bac2c24d2a8b8d5d46b22af2a8fc9f8f8481812 answers_sha256=1b6402731d75c6f4017d56eba05e231b6c366db87224a702e65ae29767a70b67 unknown_commands=0
2026-12-03 15:14:12 UTC  DONE  all conditions hold
2026-12-03 15:28:00 UTC  DONE  all conditions hold
```
