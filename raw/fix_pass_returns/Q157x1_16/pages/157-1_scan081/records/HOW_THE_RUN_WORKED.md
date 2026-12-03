# How the run worked: Q157x1_16_157-1_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_16_157-1_081

Page: cote 157-1, scan 81. Written by tools/done.py from out/progress.log, 2026-12-03 17:26:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 6 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: P21 (none (G05 x0.79)).

## The log

```
2026-12-03 17:15:48 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=29
2026-12-03 17:17:04 UTC  CROP  P05 P05_c01.jpg scan_box=536,772,670,855 size=700x434
2026-12-03 17:17:04 UTC  CROP  P06 P06_c01.jpg scan_box=501,825,819,923 size=700x216
2026-12-03 17:17:04 UTC  CROP  P06 P06_c02.jpg scan_box=813,815,1211,914 size=700x174
2026-12-03 17:17:05 UTC  CROP  P11 P11_c01.jpg scan_box=217,1540,356,1625 size=700x428
2026-12-03 17:17:05 UTC  CROP  P14 P14_c01.jpg scan_box=1269,1422,1661,1548 size=700x225
2026-12-03 17:17:05 UTC  CROP  P15 P15_c01.jpg scan_box=574,1669,753,1752 size=700x325 on=G05
2026-12-03 17:17:05 UTC  CROP  P17 P17_c01.jpg scan_box=1440,1691,1661,1781 size=700x285
2026-12-03 17:17:05 UTC  CROP  P18 P18_c01.jpg scan_box=234,1941,358,2021 size=700x452
2026-12-03 17:17:06 UTC  CROP  P22 P22_c01.jpg scan_box=972,1948,1327,2088 size=700x276
2026-12-03 17:17:06 UTC  CROP  P23 P23_c01.jpg scan_box=1520,2067,1664,2144 size=700x374
2026-12-03 17:17:06 UTC  CROP  P24 P24_c01.jpg scan_box=694,2161,790,2255 size=700x685
2026-12-03 17:17:06 UTC  CROP  P27 P27_c01.jpg scan_box=1548,2128,1664,2224 size=700x579
2026-12-03 17:17:07 UTC  CROP  P29 P29_c01.jpg scan_box=784,2235,1105,2332 size=700x212
2026-12-03 17:17:07 UTC  CROP  P30 P30_c01.jpg scan_box=1123,318,1657,552 size=700x307
2026-12-03 17:17:07 UTC  CROP  P30 P30_c02.jpg scan_box=1183,481,1656,775 size=700x435
2026-12-03 17:17:07 UTC  CROP  P31 P31_c01.jpg scan_box=7,171,423,791 size=470x700 on=page.jpg
2026-12-03 17:17:07 UTC  CROP  P31 P31_c02.jpg scan_box=235,0,663,387 size=700x633 on=page.jpg
2026-12-03 17:18:20 UTC  CROP  P22 P22_c02.jpg scan_box=1323,1955,1599,2105 size=700x380
2026-12-03 17:19:21 UTC  READINGS  places=15 letters=15 seen_sha256=89231165463669b7c01e70b7185a1d54df0f9aa97628cbff03fa355c414d2ba0
2026-12-03 17:22:19 UTC  CROP  X01 X01_c01.jpg scan_box=342,1936,713,2022 size=700x162 on=G05
2026-12-03 17:25:15 UTC  APPLY  places=15 changed=11 page_sha256=c99c10a375d6d022d2865f966d932083a852372e3797f1afce2dee97b276ce28 answers_sha256=39c5a9f7815ddae5086f16dd75931abbc6a364f86e7bc5b7916ec377910d805a unknown_commands=0
2026-12-03 17:25:15 UTC  DONE  all conditions hold
2026-12-03 17:26:19 UTC  DONE  all conditions hold
```
