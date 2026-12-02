# How the run worked: Q10s_09_10_143

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_09_10_143

Page: cote 10, scan 143. Written by tools/done.py from out/progress.log, 2026-12-02 16:27:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:01:46 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=29
2026-12-02 16:03:33 UTC  CROP  P03 P03_c01.jpg scan_box=616,335,893,436 size=700x255
2026-12-02 16:03:33 UTC  CROP  P08 P08_c01.jpg scan_box=1000,475,1373,555 size=700x150
2026-12-02 16:03:33 UTC  CROP  P10 P10_c01.jpg scan_box=424,689,656,773 size=700x253
2026-12-02 16:03:33 UTC  CROP  P11 P11_c01.jpg scan_box=286,778,721,884 size=700x171
2026-12-02 16:03:33 UTC  CROP  P11 P11_c02.jpg scan_box=751,773,991,869 size=700x280
2026-12-02 16:03:33 UTC  CROP  P12 P12_c01.jpg scan_box=1039,756,1492,866 size=700x170
2026-12-02 16:03:33 UTC  CROP  P13 P13_c01.jpg scan_box=279,951,555,1040 size=700x226
2026-12-02 16:03:34 UTC  CROP  P16 P16_c01.jpg scan_box=856,1118,965,1189 size=700x456
2026-12-02 16:03:34 UTC  CROP  P18 P18_c01.jpg scan_box=633,1217,1118,1320 size=700x149
2026-12-02 16:03:34 UTC  CROP  P18 P18_c02.jpg scan_box=1111,1220,1497,1317 size=700x176
2026-12-02 16:03:34 UTC  CROP  P19 P19_c01.jpg scan_box=328,1368,697,1439 size=700x135
2026-12-02 16:03:34 UTC  CROP  P20 P20_c01.jpg scan_box=990,1347,1503,1429 size=700x112
2026-12-02 16:03:34 UTC  CROP  P21 P21_c01.jpg scan_box=1129,1407,1475,1467 size=700x121
2026-12-02 16:03:35 UTC  CROP  P22 P22_c01.jpg scan_box=746,1512,847,1572 size=700x416
2026-12-02 16:03:35 UTC  CROP  P24 P24_c01.jpg scan_box=803,1557,1315,1641 size=700x115
2026-12-02 16:03:35 UTC  CROP  P26 P26_c01.jpg scan_box=1236,1655,1445,1709 size=700x181
2026-12-02 16:03:35 UTC  CROP  P27 P27_c01.jpg scan_box=933,1736,1232,1823 size=700x204
2026-12-02 16:03:35 UTC  CROP  P28 P28_c01.jpg scan_box=1119,1907,1573,1993 size=700x133
2026-12-02 16:03:36 UTC  CROP  P33 P33_c01.jpg scan_box=18,3,163,155 size=668x700 on=page.jpg
2026-12-02 16:03:36 UTC  CROP  X01 X01_c01.jpg scan_box=432,1344,514,1390 size=700x393 on=G04
2026-12-02 16:22:41 UTC  READINGS  places=17 letters=18 seen_sha256=2c0f0f21beb174aea68ff2772d33e6a0b0e70194f7dfca91d3d37fe2385c61e6
2026-12-02 16:26:58 UTC  APPLY  places=17 changed=11 page_sha256=ab7477aef9f59a1db2724556ef5ff5f8dabfe5e4bdee3f63a0b8d69f5adc9ffd answers_sha256=8a68a143b5b4fd0ae21a4d06ebb791009cd93e4a044d4ab877ca01be8c61e206 unknown_commands=0
2026-12-02 16:26:58 UTC  DONE  all conditions hold
2026-12-02 16:27:56 UTC  DONE  all conditions hold
```
