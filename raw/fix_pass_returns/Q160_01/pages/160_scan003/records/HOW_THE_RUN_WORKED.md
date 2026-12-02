# How the run worked: Q160_01_160_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_01_160_003

Page: cote 160, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:24:17 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=41
2026-12-02 08:25:36 UTC  CROP  P06 P06_c01.jpg scan_box=572,134,1009,238 size=700x167
2026-12-02 08:25:36 UTC  CROP  P06 P06_c02.jpg scan_box=1102,288,1618,361 size=700x99
2026-12-02 08:25:36 UTC  CROP  P07 P07_c01.jpg scan_box=191,405,367,473 size=700x270
2026-12-02 08:25:37 UTC  CROP  P08 P08_c01.jpg scan_box=397,407,476,480 size=700x647
2026-12-02 08:25:37 UTC  CROP  P09 P09_c01.jpg scan_box=647,367,972,462 size=700x205
2026-12-02 08:25:37 UTC  CROP  P10 P10_c01.jpg scan_box=971,389,1194,487 size=700x308
2026-12-02 08:25:37 UTC  CROP  P11 P11_c01.jpg scan_box=1458,382,1662,486 size=700x357
2026-12-02 08:25:37 UTC  CROP  P12 P12_c01.jpg scan_box=1012,471,1296,549 size=700x192
2026-12-02 08:25:37 UTC  CROP  P13 P13_c01.jpg scan_box=451,559,630,648 size=700x348
2026-12-02 08:25:38 UTC  CROP  P17 P17_c01.jpg scan_box=204,653,533,866 size=700x453
2026-12-02 08:25:38 UTC  CROP  P20 P20_c01.jpg scan_box=849,744,1071,859 size=700x363
2026-12-02 08:25:38 UTC  CROP  P21 P21_c01.jpg scan_box=1333,750,1503,828 size=700x321
2026-12-02 08:25:38 UTC  CROP  P22 P22_c01.jpg scan_box=648,836,958,917 size=700x183
2026-12-02 08:25:38 UTC  CROP  P22 P22_c02.jpg scan_box=806,902,1561,1009 size=700x99
2026-12-02 08:25:38 UTC  CROP  P23 P23_c01.jpg scan_box=607,1069,979,1160 size=700x171
2026-12-02 08:25:39 UTC  CROP  P23 P23_c02.jpg scan_box=1083,1055,1347,1161 size=700x281
2026-12-02 08:25:39 UTC  CROP  P23 P23_c03.jpg scan_box=476,1170,1275,1326 size=700x137
2026-12-02 08:25:39 UTC  CROP  P24 P24_c01.jpg scan_box=520,1345,971,1516 size=700x265
2026-12-02 08:25:39 UTC  CROP  P24 P24_c02.jpg scan_box=962,1360,1297,1467 size=700x224
2026-12-02 08:25:39 UTC  CROP  P25 P25_c01.jpg scan_box=1086,1514,1175,1581 size=700x527
2026-12-02 08:25:39 UTC  CROP  P27 P27_c01.jpg scan_box=437,1589,618,1688 size=700x383
2026-12-02 08:25:40 UTC  CROP  P29 P29_c01.jpg scan_box=797,1656,1015,1748 size=700x295
2026-12-02 08:25:40 UTC  CROP  P35 P35_c01.jpg scan_box=649,1898,1231,1984 size=700x103
2026-12-02 08:25:40 UTC  CROP  P36 P36_c01.jpg scan_box=640,1962,1085,2211 size=700x392
2026-12-02 08:25:40 UTC  CROP  P41 P41_c01.jpg scan_box=1499,2265,1660,2346 size=700x352
2026-12-02 08:25:40 UTC  CROP  P43 P43_c01.jpg scan_box=259,618,558,850 size=700x543 on=page.jpg
2026-12-02 08:26:25 UTC  CROP  P22 P22_c03.jpg scan_box=805,917,958,1013 size=700x439
2026-12-02 08:26:25 UTC  CROP  P23 P23_c04.jpg scan_box=910,1172,1148,1256 size=700x247
2026-12-02 08:26:26 UTC  CROP  P06 P06_c03.jpg scan_box=1275,283,1454,360 size=700x301
2026-12-02 08:27:14 UTC  READINGS  places=22 letters=43 seen_sha256=806cbdece28abac0daf501c24c6ea6359700b605ec5b8944ec1d252ce3b2b9af
2026-12-02 08:28:05 UTC  CROP  P20 P20_c02.jpg scan_box=1175,750,1265,835 size=700x661
2026-12-02 08:29:29 UTC  APPLY  places=22 changed=6 page_sha256=333ee2643c553a0ab07b07974f33fdc849ee4aa443815f994c2e1c450b0d5254 answers_sha256=f6883069b95f7fdd3b76a1e5c3a5c8460dfd66f083be934f32800ef851a25f1f unknown_commands=0
2026-12-02 08:29:29 UTC  DONE  all conditions hold
2026-12-02 08:57:31 UTC  APPLY  places=22 changed=6 page_sha256=333ee2643c553a0ab07b07974f33fdc849ee4aa443815f994c2e1c450b0d5254 answers_sha256=930ff96fcd53105c1808745dcd8a18ff5478f5ac84427618f55d02d06e374651 unknown_commands=0
2026-12-02 08:57:32 UTC  DONE  all conditions hold
2026-12-02 09:01:32 UTC  DONE  all conditions hold
```
