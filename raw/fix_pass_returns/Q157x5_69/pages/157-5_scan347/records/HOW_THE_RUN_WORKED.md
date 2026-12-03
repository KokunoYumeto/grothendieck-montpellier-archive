# How the run worked: Q157x5_69_157-5_347

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_69_157-5_347

Page: cote 157-5, scan 347. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 10 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:14 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=25
2026-12-03 15:49:25 UTC  CROP  P01 P01_c01.jpg scan_box=875,91,994,184 size=700x547
2026-12-03 15:49:26 UTC  CROP  P02 P02_c01.jpg scan_box=1298,443,1470,534 size=700x370
2026-12-03 15:49:26 UTC  CROP  P04 P04_c01.jpg scan_box=851,580,1180,680 size=700x213
2026-12-03 15:49:26 UTC  CROP  P06 P06_c01.jpg scan_box=912,844,1109,969 size=700x444
2026-12-03 15:49:26 UTC  CROP  P09 P09_c01.jpg scan_box=224,1264,545,1427 size=700x355
2026-12-03 15:49:27 UTC  CROP  P17 P17_c01.jpg scan_box=260,1662,887,1807 size=700x162
2026-12-03 15:49:27 UTC  CROP  P17 P17_c02.jpg scan_box=863,1604,1567,1738 size=700x133
2026-12-03 15:49:27 UTC  CROP  P17 P17_c03.jpg scan_box=1269,1651,1681,1803 size=700x258 on=page.jpg
2026-12-03 15:49:28 UTC  CROP  P18 P18_c01.jpg scan_box=990,1534,1084,1635 size=651x700
2026-12-03 15:49:28 UTC  CROP  P19 P19_c01.jpg scan_box=1124,1514,1433,1644 size=700x294
2026-12-03 15:49:28 UTC  CROP  P20 P20_c01.jpg scan_box=485,1704,705,1843 size=700x442
2026-12-03 15:49:28 UTC  CROP  P21 P21_c01.jpg scan_box=593,1912,1206,2076 size=700x187
2026-12-03 15:49:29 UTC  CROP  P23 P23_c01.jpg scan_box=1178,2050,1380,2124 size=700x256
2026-12-03 15:49:29 UTC  CROP  P25 P25_c01.jpg scan_box=901,2224,1103,2338 size=700x395
2026-12-03 15:51:06 UTC  READINGS  places=12 letters=12 seen_sha256=c4e97c6d52191a4523fe7417d1c8557e488de9a5bfa9a11f7dbc970b2a2b840d
2026-12-03 15:52:32 UTC  APPLY  places=12 changed=11 page_sha256=96ea7d2ca964cc2298d6b38070ea65448e040d2251ca61b16bcb068ecd50d99c answers_sha256=fabd84fc6812b69f50fc8c875bd9af5fa1c19494f5331a2dbc7188734c7dc480 unknown_commands=0
2026-12-03 15:52:32 UTC  DONE  all conditions hold
2026-12-03 16:04:16 UTC  DONE  all conditions hold
```
