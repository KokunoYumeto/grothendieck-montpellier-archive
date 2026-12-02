# How the run worked: Q142s_09_142_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_09_142_071

Page: cote 142, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 16:29:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:04:22 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=31
2026-12-02 16:23:21 UTC  CROP  P01 P01_c01.jpg scan_box=1495,32,1602,111 size=700x517
2026-12-02 16:23:21 UTC  CROP  P02 P02_c01.jpg scan_box=431,157,540,231 size=700x475
2026-12-02 16:23:21 UTC  CROP  P03 P03_c01.jpg scan_box=672,336,733,404 size=628x700
2026-12-02 16:23:21 UTC  CROP  P04 P04_c01.jpg scan_box=748,332,896,399 size=700x317
2026-12-02 16:23:21 UTC  CROP  P05 P05_c01.jpg scan_box=315,421,568,496 size=700x208
2026-12-02 16:23:22 UTC  CROP  P06 P06_c01.jpg scan_box=1076,387,1162,469 size=700x667
2026-12-02 16:23:22 UTC  CROP  P07 P07_c01.jpg scan_box=1272,392,1343,463 size=700x700
2026-12-02 16:23:22 UTC  CROP  P08 P08_c01.jpg scan_box=1332,386,1386,454 size=556x700
2026-12-02 16:23:22 UTC  CROP  P09 P09_c01.jpg scan_box=709,460,828,534 size=700x435
2026-12-02 16:23:22 UTC  CROP  P10 P10_c01.jpg scan_box=1224,461,1309,532 size=700x585
2026-12-02 16:23:22 UTC  CROP  P11 P11_c01.jpg scan_box=1410,459,1636,532 size=700x226
2026-12-02 16:23:23 UTC  CROP  P12 P12_c01.jpg scan_box=306,600,629,686 size=700x186
2026-12-02 16:23:23 UTC  CROP  P15 P15_c01.jpg scan_box=527,808,833,941 size=700x304
2026-12-02 16:23:23 UTC  CROP  P19 P19_c01.jpg scan_box=1395,1018,1655,1131 size=700x304
2026-12-02 16:23:23 UTC  CROP  P22 P22_c01.jpg scan_box=392,1471,664,1558 size=700x224
2026-12-02 16:23:23 UTC  CROP  P23 P23_c01.jpg scan_box=1190,1420,1461,1520 size=700x258
2026-12-02 16:23:23 UTC  CROP  P29 P29_c01.jpg scan_box=1231,1870,1411,1953 size=700x323
2026-12-02 16:23:24 UTC  CROP  P30 P30_c01.jpg scan_box=578,2047,1051,2181 size=700x198
2026-12-02 16:23:24 UTC  CROP  P31 P31_c01.jpg scan_box=530,2195,1140,2331 size=700x156
2026-12-02 16:23:24 UTC  CROP  P31 P31_c02.jpg scan_box=1264,2155,1671,2282 size=700x218
2026-12-02 16:23:24 UTC  CROP  P34 P34_c01.jpg scan_box=23,1558,358,1882 size=700x677
2026-12-02 16:23:24 UTC  CROP  P34 P34_c02.jpg scan_box=33,1709,441,2040 size=700x568
2026-12-02 16:23:41 UTC  CROP  P22 P22_c02.jpg scan_box=564,1498,650,1580 size=700x667 on=G04
2026-12-02 16:24:31 UTC  READINGS  places=21 letters=33 seen_sha256=50185ee3892ef784cbdac3955aaff082271be275270f860ee738ca264e90c9f9
2026-12-02 16:25:26 UTC  CROP  X01 X01_c01.jpg scan_box=959,1368,1065,1451 size=700x548 on=G04
2026-12-02 16:27:42 UTC  APPLY  places=21 changed=11 page_sha256=843b2e4268f93a60a00d4c055cfbcd1422fa765e8a37c5a08e02c4cf3b1bcf41 answers_sha256=8a833f344731dd127fc8afefcdb293267d16910a2b3f0915c1d8316a76eda203 unknown_commands=0
2026-12-02 16:27:42 UTC  DONE  all conditions hold
2026-12-02 16:29:05 UTC  DONE  all conditions hold
```
