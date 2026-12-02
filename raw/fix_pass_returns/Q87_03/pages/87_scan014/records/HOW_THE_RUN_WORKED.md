# How the run worked: Q87_03_87_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_03_87_014

Page: cote 87, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 10:01:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:17:55 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=30
2026-12-02 09:19:41 UTC  CROP  P01 P01_c01.jpg scan_box=818,261,1272,372 size=700x171
2026-12-02 09:19:41 UTC  CROP  P02 P02_c01.jpg scan_box=88,366,160,428 size=700x603
2026-12-02 09:19:41 UTC  CROP  P04 P04_c01.jpg scan_box=1359,402,1655,512 size=700x260
2026-12-02 09:19:41 UTC  CROP  P10 P10_c01.jpg scan_box=1059,921,1268,1018 size=700x325
2026-12-02 09:19:41 UTC  CROP  P11 P11_c01.jpg scan_box=801,1144,1478,1232 size=700x91
2026-12-02 09:19:42 UTC  CROP  P12 P12_c01.jpg scan_box=362,1210,562,1313 size=700x360
2026-12-02 09:19:42 UTC  CROP  P13 P13_c01.jpg scan_box=473,1216,735,1322 size=700x283
2026-12-02 09:19:42 UTC  CROP  P15 P15_c01.jpg scan_box=769,1352,1079,1429 size=700x174
2026-12-02 09:19:42 UTC  CROP  P18 P18_c01.jpg scan_box=1103,1450,1299,1549 size=700x354
2026-12-02 09:19:42 UTC  CROP  P20 P20_c01.jpg scan_box=950,1705,1026,1750 size=700x414
2026-12-02 09:19:42 UTC  CROP  P21 P21_c01.jpg scan_box=1450,1832,1660,1907 size=700x250
2026-12-02 09:19:42 UTC  CROP  P22 P22_c01.jpg scan_box=601,1890,826,1978 size=700x274
2026-12-02 09:19:43 UTC  CROP  P23 P23_c01.jpg scan_box=1200,1907,1350,1983 size=700x355
2026-12-02 09:19:43 UTC  CROP  P24 P24_c01.jpg scan_box=1352,1890,1496,1981 size=700x442
2026-12-02 09:19:43 UTC  CROP  P25 P25_c01.jpg scan_box=546,1961,909,2041 size=700x154
2026-12-02 09:19:43 UTC  CROP  P26 P26_c01.jpg scan_box=782,2006,997,2074 size=700x221
2026-12-02 09:19:43 UTC  CROP  P27 P27_c01.jpg scan_box=452,2190,857,2263 size=700x126
2026-12-02 09:19:43 UTC  CROP  P29 P29_c01.jpg scan_box=1604,2214,1656,2283 size=528x700
2026-12-02 09:19:43 UTC  CROP  P30 P30_c01.jpg scan_box=1457,2268,1675,2340 size=700x231
2026-12-02 09:21:38 UTC  READINGS  places=19 letters=37 seen_sha256=50e1ebcc04512675f66dcd23f3b58e3f8a620e3e7b72e761a8939a02a5e58a15
2026-12-02 09:23:33 UTC  CROP  X01 X01_c01.jpg scan_box=1377,1258,1589,1331 size=700x241 on=G04
2026-12-02 09:24:58 UTC  CROP  X01 X01_c02.jpg scan_box=1052,924,1270,1017 size=700x299 on=G03
2026-12-02 09:26:40 UTC  APPLY  places=19 changed=9 page_sha256=6894d9d78dc9787005ef11d2cf004bf6515aa2f3c7d5248a26f8b1b69262464e answers_sha256=6df79783365c94c4cdc1d4dfab77124f95073bba424b8504d894d388c2d52c51 unknown_commands=0
2026-12-02 09:26:40 UTC  DONE  all conditions hold
2026-12-02 10:01:39 UTC  DONE  all conditions hold
```
