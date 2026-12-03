# How the run worked: Q157x5_19_157-5_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_19_157-5_095

Page: cote 157-5, scan 95. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:41 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=19
2026-12-03 15:28:48 UTC  CROP  P01 P01_c01.jpg scan_box=1210,91,1358,170 size=700x374
2026-12-03 15:28:48 UTC  CROP  P02 P02_c01.jpg scan_box=708,279,1055,367 size=700x178
2026-12-03 15:28:49 UTC  CROP  P04 P04_c01.jpg scan_box=733,629,952,730 size=700x323
2026-12-03 15:28:49 UTC  CROP  P05 P05_c01.jpg scan_box=1218,778,1509,887 size=700x262
2026-12-03 15:28:49 UTC  CROP  P07 P07_c01.jpg scan_box=1047,1151,1229,1259 size=700x415
2026-12-03 15:28:49 UTC  CROP  P07 P07_c02.jpg scan_box=1297,1210,1504,1380 size=700x575
2026-12-03 15:28:50 UTC  CROP  P09 P09_c01.jpg scan_box=282,1933,440,2024 size=700x403
2026-12-03 15:28:51 UTC  CROP  P12 P12_c01.jpg scan_box=1089,1915,1461,2016 size=700x190
2026-12-03 15:28:51 UTC  CROP  P13 P13_c01.jpg scan_box=583,2072,835,2162 size=700x250
2026-12-03 15:28:51 UTC  CROP  P16 P16_c01.jpg scan_box=644,2237,803,2326 size=700x392
2026-12-03 15:28:51 UTC  CROP  P19 P19_c01.jpg scan_box=1467,2206,1610,2305 size=700x485
2026-12-03 15:28:52 UTC  CROP  P20 P20_c01.jpg scan_box=308,1580,470,1734 size=700x665
2026-12-03 15:30:34 UTC  READINGS  places=11 letters=11 seen_sha256=b5f0fc75fca73ac382dd6c9e657508c6ef69ec8130a75e9a7ca1f4242642dd5d
2026-12-03 15:32:14 UTC  CROP  P05 P05_c02.jpg scan_box=1067,811,1217,941 size=700x607
2026-12-03 15:32:14 UTC  CROP  P07 P07_c03.jpg scan_box=1295,1377,1646,1510 size=700x265 on=G04
2026-12-03 15:34:35 UTC  APPLY  places=11 changed=11 page_sha256=ea15912c21757293c1ee10aff404b1310d0eae1d4cf5d97bc1d478700789f0ff answers_sha256=9ed421ac6442bad331775ed05cecd1b18e890334aebe5202abeec6f1f469a911 unknown_commands=0
2026-12-03 15:34:35 UTC  DONE  all conditions hold
```
