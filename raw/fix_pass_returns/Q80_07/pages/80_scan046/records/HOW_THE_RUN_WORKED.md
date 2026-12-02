# How the run worked: Q80_07_80_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_07_80_046

Page: cote 80, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 5 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 21 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:34:35 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=45
2026-12-02 09:36:20 UTC  CROP  P02 P02_c01.jpg scan_box=717,30,883,117 size=700x367
2026-12-02 09:36:20 UTC  CROP  P03 P03_c01.jpg scan_box=429,127,577,228 size=700x478
2026-12-02 09:36:20 UTC  CROP  P05 P05_c01.jpg scan_box=1273,128,1478,226 size=700x335
2026-12-02 09:36:21 UTC  CROP  P06 P06_c01.jpg scan_box=369,244,687,322 size=700x172
2026-12-02 09:36:21 UTC  CROP  P08 P08_c01.jpg scan_box=185,345,402,437 size=700x297
2026-12-02 09:36:22 UTC  CROP  P09 P09_c01.jpg scan_box=563,325,821,421 size=700x260
2026-12-02 09:36:22 UTC  CROP  P10 P10_c01.jpg scan_box=1064,308,1215,399 size=700x422
2026-12-02 09:36:23 UTC  CROP  P12 P12_c01.jpg scan_box=797,438,943,517 size=700x379
2026-12-02 09:36:23 UTC  CROP  P14 P14_c01.jpg scan_box=1464,420,1593,502 size=700x445
2026-12-02 09:36:24 UTC  CROP  P15 P15_c01.jpg scan_box=931,513,1012,591 size=700x674
2026-12-02 09:36:24 UTC  CROP  P16 P16_c01.jpg scan_box=1267,502,1415,583 size=700x383
2026-12-02 09:36:24 UTC  CROP  P17 P17_c01.jpg scan_box=340,629,588,718 size=700x251
2026-12-02 09:36:25 UTC  CROP  P19 P19_c01.jpg scan_box=221,739,356,811 size=700x373
2026-12-02 09:36:25 UTC  CROP  P21 P21_c01.jpg scan_box=1355,694,1653,764 size=700x164
2026-12-02 09:36:26 UTC  CROP  P22 P22_c01.jpg scan_box=1223,725,1664,806 size=700x129
2026-12-02 09:36:26 UTC  CROP  P24 P24_c01.jpg scan_box=1426,785,1518,864 size=700x601
2026-12-02 09:36:27 UTC  CROP  P29 P29_c01.jpg scan_box=1350,1153,1517,1230 size=700x323
2026-12-02 09:36:27 UTC  CROP  P32 P32_c01.jpg scan_box=1273,1398,1361,1469 size=700x565
2026-12-02 09:36:28 UTC  CROP  P33 P33_c01.jpg scan_box=1359,1414,1469,1491 size=700x490
2026-12-02 09:36:28 UTC  CROP  P34 P34_c01.jpg scan_box=1458,1406,1611,1479 size=700x334
2026-12-02 09:36:29 UTC  CROP  P36 P36_c01.jpg scan_box=1343,1492,1585,1579 size=700x252
2026-12-02 09:36:29 UTC  CROP  P39 P39_c01.jpg scan_box=182,1810,289,1865 size=700x360
2026-12-02 09:36:30 UTC  CROP  P40 P40_c01.jpg scan_box=394,1758,539,1844 size=700x415
2026-12-02 09:36:30 UTC  CROP  P42 P42_c01.jpg scan_box=451,1852,603,1965 size=700x520
2026-12-02 09:36:31 UTC  CROP  P44 P44_c01.jpg scan_box=680,1693,805,1789 size=700x538
2026-12-02 09:36:31 UTC  CROP  P45 P45_c01.jpg scan_box=0,1625,151,1765 size=700x649 on=page.jpg
2026-12-02 09:36:32 UTC  CROP  P47 P47_c01.jpg scan_box=1435,1954,1523,2034 size=700x636
2026-12-02 09:36:32 UTC  CROP  P48 P48_c01.jpg scan_box=1006,2069,1112,2162 size=700x614
2026-12-02 09:36:33 UTC  CROP  P49 P49_c01.jpg scan_box=574,2186,766,2253 size=700x244
2026-12-02 09:38:26 UTC  READINGS  places=29 letters=57 seen_sha256=b968e86f6d889dd9be49aa58b876a10c8c0444e5e0e29196f4330ce89f4c56de
2026-12-02 09:39:21 UTC  CROP  P24 P24_c02.jpg scan_box=473,868,720,943 size=700x213 on=G02
2026-12-02 09:39:21 UTC  CROP  P47 P47_c02.jpg scan_box=1386,1962,1676,2100 size=700x333 on=G05
2026-12-02 09:40:58 UTC  APPLY  places=29 changed=10 page_sha256=ff8cf540608c199ff4cf298ab553d0d2d0104017ec044dc84eba9fb760e910bf answers_sha256=d2154c2455b4d3ee636b4eeb00705965ecdd4f20873498c4c7a6df4ebe49bea4 unknown_commands=0
2026-12-02 09:40:58 UTC  DONE  all conditions hold
2026-12-02 09:47:30 UTC  DONE  all conditions hold
```
