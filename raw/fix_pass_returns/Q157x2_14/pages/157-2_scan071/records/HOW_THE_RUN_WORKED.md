# How the run worked: Q157x2_14_157-2_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_14_157-2_071

Page: cote 157-2, scan 71. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:44 UTC.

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
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:36 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=16
2026-12-03 15:40:49 UTC  CROP  P01 P01_c01.jpg scan_box=206,191,311,252 size=700x407
2026-12-03 15:40:50 UTC  CROP  P02 P02_c01.jpg scan_box=1298,296,1605,373 size=700x176
2026-12-03 15:40:50 UTC  CROP  P03 P03_c01.jpg scan_box=867,574,1133,647 size=700x192
2026-12-03 15:40:50 UTC  CROP  P05 P05_c01.jpg scan_box=561,1526,863,1645 size=700x276
2026-12-03 15:40:50 UTC  CROP  P06 P06_c01.jpg scan_box=901,1553,1211,1646 size=700x210
2026-12-03 15:40:51 UTC  CROP  P06 P06_c02.jpg scan_box=1255,1556,1579,1647 size=700x197
2026-12-03 15:40:51 UTC  CROP  P08 P08_c01.jpg scan_box=963,1671,1092,1732 size=700x331
2026-12-03 15:40:52 UTC  CROP  P09 P09_c01.jpg scan_box=1310,1669,1527,1747 size=700x252
2026-12-03 15:40:52 UTC  CROP  P11 P11_c01.jpg scan_box=1056,1743,1185,1806 size=700x342
2026-12-03 15:40:53 UTC  CROP  P12 P12_c01.jpg scan_box=1005,1921,1178,2007 size=700x348
2026-12-03 15:40:54 UTC  CROP  P13 P13_c01.jpg scan_box=304,2096,526,2167 size=700x224
2026-12-03 15:40:55 UTC  CROP  P14 P14_c01.jpg scan_box=298,2179,490,2252 size=700x266
2026-12-03 15:40:55 UTC  CROP  P15 P15_c01.jpg scan_box=1267,2160,1495,2238 size=700x239
2026-12-03 15:40:55 UTC  CROP  P17 P17_c01.jpg scan_box=31,1770,299,2061 size=645x700 on=page.jpg
2026-12-03 15:42:40 UTC  CROP  P01 P01_c02.jpg scan_box=212,203,275,274 size=621x700
2026-12-03 15:42:59 UTC  READINGS  places=12 letters=12 seen_sha256=1527394837f49ad588f5decf39bffdc74393a9c727883535f833d1447eaa208c
2026-12-03 15:46:11 UTC  APPLY  places=12 changed=10 page_sha256=45bd984d8b33f736b9fca1b0613075203abf840c21299216925c3bff0ee9ec6a answers_sha256=d5786b7d6fda8988fe1c4405c5c64ad1683a22d0fe0231d5eae3a1ba430d8c0e unknown_commands=0
2026-12-03 15:46:11 UTC  DONE  all conditions hold
2026-12-03 15:53:44 UTC  DONE  all conditions hold
```
