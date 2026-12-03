# How the run worked: Q156x6_05_156-6_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_05_156-6_055

Page: cote 156-6, scan 55. Written by tools/done.py from out/progress.log, 2026-12-03 13:00:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 5 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:54:09 UTC  PLACES  places=15 pictures=5 his=6 placed_by_map=19
2026-12-03 12:55:21 UTC  CROP  P02 P02_c01.jpg scan_box=1227,205,1340,273 size=700x421
2026-12-03 12:55:21 UTC  CROP  P03 P03_c01.jpg scan_box=366,421,447,507 size=659x700
2026-12-03 12:55:21 UTC  CROP  P04 P04_c01.jpg scan_box=1322,480,1461,570 size=700x453
2026-12-03 12:55:21 UTC  CROP  P05 P05_c01.jpg scan_box=511,644,647,715 size=700x365
2026-12-03 12:55:22 UTC  CROP  P06 P06_c01.jpg scan_box=958,608,1053,682 size=700x545
2026-12-03 12:55:22 UTC  CROP  P07 P07_c01.jpg scan_box=211,705,505,834 size=700x307
2026-12-03 12:55:22 UTC  CROP  P07 P07_c02.jpg scan_box=289,945,817,1072 size=700x168
2026-12-03 12:55:22 UTC  CROP  P08 P08_c01.jpg scan_box=484,1172,799,1295 size=700x273
2026-12-03 12:55:22 UTC  CROP  P09 P09_c01.jpg scan_box=433,1377,514,1461 size=675x700
2026-12-03 12:55:22 UTC  CROP  P11 P11_c01.jpg scan_box=847,1416,975,1489 size=700x399
2026-12-03 12:55:22 UTC  CROP  P13 P13_c01.jpg scan_box=1062,1769,1386,1888 size=700x257 on=G05
2026-12-03 12:55:22 UTC  CROP  P14 P14_c01.jpg scan_box=775,1922,1172,1994 size=700x127
2026-12-03 12:55:23 UTC  CROP  P15 P15_c01.jpg scan_box=533,1994,643,2072 size=700x496
2026-12-03 12:55:23 UTC  CROP  P16 P16_c01.jpg scan_box=1009,1960,1111,2046 size=700x590
2026-12-03 12:55:23 UTC  CROP  P17 P17_c01.jpg scan_box=1053,2044,1160,2116 size=700x471
2026-12-03 12:55:23 UTC  CROP  P17 P17_c02.jpg scan_box=426,2166,535,2241 size=700x482
2026-12-03 12:56:53 UTC  READINGS  places=15 letters=28 seen_sha256=2be8415becec3d30657d6c17cc59fef285e2a99f6c99fe95903a9aa730cdbe61
2026-12-03 12:57:52 UTC  CROP  P14 P14_c02.jpg scan_box=1392,1923,1489,1983 size=700x433
2026-12-03 12:57:52 UTC  CROP  P07 P07_c03.jpg scan_box=758,928,851,1053 size=521x700
2026-12-03 13:00:11 UTC  APPLY  places=15 changed=11 page_sha256=45eef79c1e91a1cd885b73157554fb8fb0ad142285dd5cdbd20a492543fa1097 answers_sha256=2ef8314c723395eb2db0545868d0c37291cb10b87d4ce1b2921f3fa370554582 unknown_commands=0
2026-12-03 13:00:11 UTC  DONE  all conditions hold
```
