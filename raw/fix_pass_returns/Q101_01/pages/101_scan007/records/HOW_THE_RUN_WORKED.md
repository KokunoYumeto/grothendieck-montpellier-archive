# How the run worked: Q101_01_101_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_01_101_007

Page: cote 101, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:42 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=24
2026-12-02 12:43:06 UTC  CROP  P02 P02_c01.jpg scan_box=956,139,1110,199 size=700x273
2026-12-02 12:43:06 UTC  CROP  P03 P03_c01.jpg scan_box=1146,140,1229,193 size=700x447
2026-12-02 12:43:06 UTC  CROP  P04 P04_c01.jpg scan_box=219,219,404,295 size=700x288
2026-12-02 12:43:06 UTC  CROP  P06 P06_c01.jpg scan_box=537,493,684,563 size=700x333
2026-12-02 12:43:06 UTC  CROP  P06 P06_c02.jpg scan_box=804,491,1101,585 size=700x222
2026-12-02 12:43:07 UTC  CROP  P07 P07_c01.jpg scan_box=252,598,495,673 size=700x216
2026-12-02 12:43:07 UTC  CROP  P08 P08_c01.jpg scan_box=586,667,848,741 size=700x198
2026-12-02 12:43:07 UTC  CROP  P08 P08_c02.jpg scan_box=920,638,1252,743 size=700x221
2026-12-02 12:43:07 UTC  CROP  P09 P09_c01.jpg scan_box=658,757,751,802 size=700x339
2026-12-02 12:43:07 UTC  CROP  P11 P11_c01.jpg scan_box=963,753,1234,820 size=700x173
2026-12-02 12:43:08 UTC  CROP  P12 P12_c01.jpg scan_box=925,910,1157,1017 size=700x323
2026-12-02 12:43:08 UTC  CROP  P12 P12_c02.jpg scan_box=1245,899,1595,994 size=700x190
2026-12-02 12:43:08 UTC  CROP  P13 P13_c01.jpg scan_box=626,1009,1216,1083 size=700x88
2026-12-02 12:43:08 UTC  CROP  P14 P14_c01.jpg scan_box=557,1100,927,1166 size=700x125
2026-12-02 12:43:08 UTC  CROP  P15 P15_c01.jpg scan_box=1256,1071,1509,1136 size=700x180
2026-12-02 12:43:09 UTC  CROP  P16 P16_c01.jpg scan_box=1080,1140,1307,1215 size=700x231
2026-12-02 12:43:09 UTC  CROP  P17 P17_c01.jpg scan_box=346,1385,495,1476 size=700x428
2026-12-02 12:43:09 UTC  CROP  P18 P18_c01.jpg scan_box=494,1461,706,1534 size=700x241
2026-12-02 12:43:09 UTC  CROP  P19 P19_c01.jpg scan_box=378,1545,669,1611 size=700x159
2026-12-02 12:43:09 UTC  CROP  P20 P20_c01.jpg scan_box=966,1515,1040,1591 size=682x700
2026-12-02 12:43:10 UTC  CROP  P21 P21_c01.jpg scan_box=1066,1524,1265,1590 size=700x232
2026-12-02 12:43:10 UTC  CROP  P22 P22_c01.jpg scan_box=1160,1608,1284,1674 size=700x373
2026-12-02 12:43:10 UTC  CROP  P23 P23_c01.jpg scan_box=412,1697,733,1822 size=700x273
2026-12-02 12:43:10 UTC  CROP  P23 P23_c02.jpg scan_box=823,1684,1123,1808 size=700x289
2026-12-02 12:43:10 UTC  CROP  P23 P23_c03.jpg scan_box=1102,1901,1426,1985 size=700x181
2026-12-02 12:43:10 UTC  CROP  P24 P24_c01.jpg scan_box=790,2071,984,2136 size=700x235
2026-12-02 12:45:04 UTC  READINGS  places=20 letters=40 seen_sha256=8f314b754c03b264c63ff63c2f47c2b2f624f6b52a7a3df1917bcf24479e6bdc
2026-12-02 12:46:50 UTC  CROP  P08 P08_c03.jpg scan_box=831,678,907,727 size=700x451
2026-12-02 12:47:30 UTC  CROP  X01 X01_c01.jpg scan_box=1412,200,1550,284 size=700x426 on=G01
2026-12-02 12:47:31 UTC  CROP  X02 X02_c01.jpg scan_box=729,759,958,833 size=700x226 on=G02
2026-12-02 12:50:06 UTC  APPLY  places=20 changed=14 page_sha256=7f1181ab9d957b1853767a075c8001ae382cfdf29d47514c43d660b0e38133aa answers_sha256=b411dc0938c6942ee24d48d73663a65d669f66f85f4df5f9cfbe992a1e38ac0a unknown_commands=0
2026-12-02 12:50:06 UTC  DONE  all conditions hold
2026-12-02 12:55:14 UTC  DONE  all conditions hold
```
