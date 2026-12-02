# How the run worked: Q111_02_111_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q111_02_111_007

Page: cote 111, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:28:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 10 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:26 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=28
2026-12-02 08:46:16 UTC  CROP  P01 P01_c01.jpg scan_box=414,300,481,345 size=700x470
2026-12-02 08:46:16 UTC  CROP  P02 P02_c01.jpg scan_box=1565,296,1688,349 size=700x302
2026-12-02 08:46:16 UTC  CROP  P03 P03_c01.jpg scan_box=631,374,713,420 size=700x393
2026-12-02 08:46:16 UTC  CROP  P04 P04_c01.jpg scan_box=1399,369,1688,422 size=700x128
2026-12-02 08:46:16 UTC  CROP  P06 P06_c01.jpg scan_box=469,584,534,631 size=700x506
2026-12-02 08:46:17 UTC  CROP  P07 P07_c01.jpg scan_box=541,580,633,632 size=700x396
2026-12-02 08:46:17 UTC  CROP  P08 P08_c01.jpg scan_box=1130,672,1343,721 size=700x161
2026-12-02 08:46:17 UTC  CROP  P09 P09_c01.jpg scan_box=217,747,369,796 size=700x226
2026-12-02 08:46:17 UTC  CROP  P10 P10_c01.jpg scan_box=374,732,430,802 size=560x700
2026-12-02 08:46:17 UTC  CROP  P11 P11_c01.jpg scan_box=1069,806,1148,871 size=700x576
2026-12-02 08:46:17 UTC  CROP  P12 P12_c01.jpg scan_box=299,862,572,938 size=700x195
2026-12-02 08:46:17 UTC  CROP  P13 P13_c01.jpg scan_box=1571,886,1623,931 size=700x606
2026-12-02 08:46:18 UTC  CROP  P14 P14_c01.jpg scan_box=1629,873,1687,950 size=527x700
2026-12-02 08:46:18 UTC  CROP  P16 P16_c01.jpg scan_box=629,1004,756,1082 size=700x430
2026-12-02 08:46:18 UTC  CROP  P18 P18_c01.jpg scan_box=868,1081,1034,1159 size=700x329
2026-12-02 08:46:18 UTC  CROP  P19 P19_c01.jpg scan_box=219,1162,366,1250 size=700x419
2026-12-02 08:46:18 UTC  CROP  P19 P19_c02.jpg scan_box=379,1161,499,1242 size=700x472
2026-12-02 08:46:18 UTC  CROP  P20 P20_c01.jpg scan_box=1463,1254,1688,1302 size=700x149
2026-12-02 08:46:19 UTC  CROP  P21 P21_c01.jpg scan_box=1511,1322,1687,1373 size=700x203
2026-12-02 08:46:19 UTC  CROP  P22 P22_c01.jpg scan_box=1376,1466,1450,1509 size=700x407
2026-12-02 08:46:19 UTC  CROP  P23 P23_c01.jpg scan_box=752,1533,1051,1584 size=700x119
2026-12-02 08:46:19 UTC  CROP  P25 P25_c01.jpg scan_box=1355,1675,1688,1727 size=700x109
2026-12-02 08:46:19 UTC  CROP  P26 P26_c01.jpg scan_box=224,1751,279,1798 size=700x598
2026-12-02 08:46:19 UTC  CROP  P27 P27_c01.jpg scan_box=857,1809,919,1873 size=678x700
2026-12-02 08:46:20 UTC  CROP  P28 P28_c01.jpg scan_box=218,1892,750,1950 size=700x76
2026-12-02 08:47:40 UTC  READINGS  places=24 letters=42 seen_sha256=1fd86167d28b7448214064b295aa6d7e060966857d54f1d30b9e9529e784b0ff
2026-12-02 08:48:46 UTC  CROP  P03 P03_c02.jpg scan_box=528,369,629,422 size=700x367
2026-12-02 08:48:46 UTC  CROP  P23 P23_c02.jpg scan_box=758,1534,822,1581 size=700x514
2026-12-02 08:50:52 UTC  APPLY  places=24 changed=3 page_sha256=56ff63ee513fc69013c6a2194c24a3a115fc4c06958ba46d510f4300ca8fc64a answers_sha256=ab8f91f20ebe225ff4f3b8e46106a3c9bccb6f716e850e35d43b644639fdf60c unknown_commands=0
2026-12-02 08:50:52 UTC  DONE  all conditions hold
2026-12-02 09:19:52 UTC  APPLY  places=24 changed=3 page_sha256=56ff63ee513fc69013c6a2194c24a3a115fc4c06958ba46d510f4300ca8fc64a answers_sha256=5c849cdd60782e3e1d32d3ffd08beb57debc575dcbccdae23fdb5848405fd686 unknown_commands=0
2026-12-02 09:19:52 UTC  DONE  all conditions hold
2026-12-02 09:28:57 UTC  DONE  all conditions hold
```
