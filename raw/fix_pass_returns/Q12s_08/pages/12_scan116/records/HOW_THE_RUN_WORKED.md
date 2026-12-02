# How the run worked: Q12s_08_12_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_08_12_116

Page: cote 12, scan 116. Written by tools/done.py from out/progress.log, 2026-12-02 15:52:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 13 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 8 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:46:27 UTC  PLACES  places=18 pictures=5 his=1 placed_by_map=20
2026-12-02 15:47:47 UTC  CROP  P05 P05_c01.jpg scan_box=359,472,815,569 size=700x149
2026-12-02 15:47:47 UTC  CROP  P06 P06_c01.jpg scan_box=482,705,649,786 size=700x340
2026-12-02 15:47:47 UTC  CROP  P09 P09_c01.jpg scan_box=653,823,1229,908 size=700x103
2026-12-02 15:47:47 UTC  CROP  P10 P10_c01.jpg scan_box=1206,826,1629,893 size=700x111
2026-12-02 15:47:48 UTC  CROP  P12 P12_c01.jpg scan_box=396,982,915,1078 size=700x129
2026-12-02 15:47:48 UTC  CROP  P12 P12_c02.jpg scan_box=966,978,1440,1075 size=700x143
2026-12-02 15:47:48 UTC  CROP  P13 P13_c01.jpg scan_box=701,1122,939,1205 size=700x244
2026-12-02 15:47:48 UTC  CROP  P13 P13_c02.jpg scan_box=955,1078,1266,1219 size=700x317
2026-12-02 15:47:48 UTC  CROP  P14 P14_c01.jpg scan_box=542,1310,939,1402 size=700x162
2026-12-02 15:47:48 UTC  CROP  P16 P16_c01.jpg scan_box=849,1389,1318,1465 size=700x113
2026-12-02 15:47:48 UTC  CROP  P18 P18_c01.jpg scan_box=1429,1523,1665,1598 size=700x222
2026-12-02 15:47:49 UTC  CROP  P19 P19_c01.jpg scan_box=766,1674,1013,1790 size=700x329
2026-12-02 15:47:49 UTC  CROP  P20 P20_c01.jpg scan_box=514,1794,717,1873 size=700x272
2026-12-02 15:47:49 UTC  CROP  P21 P21_c01.jpg scan_box=32,1584,469,1774 size=700x304
2026-12-02 15:47:49 UTC  CROP  P22 P22_c01.jpg scan_box=590,2079,943,2123 size=700x87
2026-12-02 15:47:49 UTC  CROP  P23 P23_c01.jpg scan_box=1391,1990,1536,2058 size=700x328
2026-12-02 15:49:03 UTC  READINGS  places=18 letters=21 seen_sha256=a78a5912f73c33e7aca6db1f3003deb5dc8a5bc3dbfd07558c9d4d7ccea9a04d
2026-12-02 15:50:25 UTC  CROP  P21 P21_c02.jpg scan_box=720,1910,851,1965 size=700x294 on=G05
2026-12-02 15:50:25 UTC  CROP  P26 P26_c01.jpg scan_box=126,1578,468,1668 size=700x184 on=G04
2026-12-02 15:50:26 UTC  CROP  P27 P27_c01.jpg scan_box=21,1637,432,1777 size=700x238 on=G04
2026-12-02 15:50:26 UTC  CROP  P28 P28_c01.jpg scan_box=112,1947,241,2052 size=700x570 on=G05
2026-12-02 15:50:26 UTC  CROP  P05 P05_c02.jpg scan_box=640,503,684,565 size=497x700
2026-12-02 15:52:17 UTC  APPLY  places=18 changed=7 page_sha256=d98586b6eb61b7345f9989f63205d8847d5a87eb89c49e6242230d311c9ca74d answers_sha256=10210c25b0247779d4d947776925f33a870d300c716d17b520dfe84428fd575d unknown_commands=0
2026-12-02 15:52:17 UTC  DONE  all conditions hold
```
