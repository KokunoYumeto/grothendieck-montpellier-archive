# How the run worked: Q156x9_10_156-9_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_10_156-9_049

Page: cote 156-9, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 15:00:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: X01 (none (G04 x1.00)).

## The log

```
2026-12-03 14:55:37 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=18
2026-12-03 14:56:33 UTC  CROP  P01 P01_c01.jpg scan_box=730,123,987,215 size=700x251
2026-12-03 14:56:33 UTC  CROP  P01 P01_c02.jpg scan_box=829,379,1014,445 size=700x250
2026-12-03 14:56:33 UTC  CROP  P02 P02_c01.jpg scan_box=763,434,845,499 size=700x555
2026-12-03 14:56:33 UTC  CROP  P03 P03_c01.jpg scan_box=609,525,942,623 size=700x206
2026-12-03 14:56:34 UTC  CROP  P04 P04_c01.jpg scan_box=691,658,837,720 size=700x297
2026-12-03 14:56:34 UTC  CROP  P06 P06_c01.jpg scan_box=565,738,678,805 size=700x415
2026-12-03 14:56:34 UTC  CROP  P07 P07_c01.jpg scan_box=1084,857,1159,924 size=700x625
2026-12-03 14:56:34 UTC  CROP  P08 P08_c01.jpg scan_box=776,924,997,1009 size=700x269
2026-12-03 14:56:34 UTC  CROP  P09 P09_c01.jpg scan_box=779,996,863,1096 size=588x700
2026-12-03 14:56:35 UTC  CROP  P12 P12_c01.jpg scan_box=552,1244,803,1324 size=700x223
2026-12-03 14:56:35 UTC  CROP  P13 P13_c01.jpg scan_box=663,1340,1228,1447 size=700x133
2026-12-03 14:56:35 UTC  CROP  P14 P14_c01.jpg scan_box=613,1512,740,1571 size=700x325
2026-12-03 14:56:35 UTC  CROP  P15 P15_c01.jpg scan_box=509,1536,1392,1682 size=700x116
2026-12-03 14:56:36 UTC  CROP  P17 P17_c01.jpg scan_box=586,2038,870,2106 size=700x168
2026-12-03 14:56:36 UTC  CROP  P18 P18_c01.jpg scan_box=339,2146,706,2208 size=700x118
2026-12-03 14:57:55 UTC  READINGS  places=12 letters=24 seen_sha256=5fc74b8aaab94d86b781055685c1c4a54225f2714607eaf5cccc6be2fa688345
2026-12-03 15:00:03 UTC  APPLY  places=12 changed=8 page_sha256=68f2259002a53d1baef97fca2a32901da39b44fdc533706ed7a48da9d7e43e2b answers_sha256=d330cebd46d2552640693a9083f2395c74068c4252bcd94c29f31a26cd4cfba0 unknown_commands=0
2026-12-03 15:00:03 UTC  DONE  all conditions hold
```
