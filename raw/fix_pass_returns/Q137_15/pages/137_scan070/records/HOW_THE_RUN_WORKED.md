# How the run worked: Q137_15_137_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_15_137_070

Page: cote 137, scan 70. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:41:36 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=22
2026-12-03 14:43:05 UTC  CROP  P01 P01_c01.jpg scan_box=268,85,383,153 size=700x414
2026-12-03 14:43:05 UTC  CROP  P02 P02_c01.jpg scan_box=381,73,611,156 size=700x253
2026-12-03 14:43:06 UTC  CROP  P04 P04_c01.jpg scan_box=955,134,1234,215 size=700x203
2026-12-03 14:43:06 UTC  CROP  P05 P05_c01.jpg scan_box=973,355,1258,443 size=700x216
2026-12-03 14:43:06 UTC  CROP  P06 P06_c01.jpg scan_box=960,515,1143,590 size=700x287
2026-12-03 14:43:06 UTC  CROP  P07 P07_c01.jpg scan_box=1234,474,1495,564 size=700x241
2026-12-03 14:43:06 UTC  CROP  P08 P08_c01.jpg scan_box=322,643,566,745 size=700x293
2026-12-03 14:43:06 UTC  CROP  P09 P09_c01.jpg scan_box=744,628,1021,707 size=700x200
2026-12-03 14:43:07 UTC  CROP  P10 P10_c01.jpg scan_box=440,971,1113,1074 size=700x107
2026-12-03 14:43:07 UTC  CROP  P11 P11_c01.jpg scan_box=1039,1243,1383,1331 size=700x179
2026-12-03 14:43:07 UTC  CROP  P12 P12_c01.jpg scan_box=1058,1397,1182,1481 size=700x474
2026-12-03 14:43:07 UTC  CROP  P13 P13_c01.jpg scan_box=474,1508,706,1612 size=700x314
2026-12-03 14:43:07 UTC  CROP  P15 P15_c01.jpg scan_box=740,1639,1019,1734 size=700x238
2026-12-03 14:43:07 UTC  CROP  P16 P16_c01.jpg scan_box=1186,1703,1305,1783 size=700x471
2026-12-03 14:43:08 UTC  CROP  P17 P17_c01.jpg scan_box=368,1807,751,1929 size=700x223
2026-12-03 14:43:08 UTC  CROP  P18 P18_c01.jpg scan_box=477,1930,545,1999 size=690x700
2026-12-03 14:43:08 UTC  CROP  P19 P19_c01.jpg scan_box=564,1899,821,1995 size=700x261
2026-12-03 14:43:08 UTC  CROP  P20 P20_c01.jpg scan_box=583,1951,1145,2054 size=700x128
2026-12-03 14:43:08 UTC  CROP  P21 P21_c01.jpg scan_box=854,2005,1403,2103 size=700x125
2026-12-03 14:43:08 UTC  CROP  P22 P22_c01.jpg scan_box=1210,2097,1332,2178 size=700x465
2026-12-03 14:44:59 UTC  READINGS  places=21 letters=39 seen_sha256=cecb6543cf78a0fc41bc96277386effe00d26d728e64e3e7d755e4cac2c13f22
2026-12-03 14:46:03 UTC  CROP  P11 P11_c02.jpg scan_box=332,1254,1004,1437 size=700x191
2026-12-03 14:46:03 UTC  CROP  X01 X01_c01.jpg scan_box=808,1307,1450,1403 size=700x105 on=G04
2026-12-03 14:47:46 UTC  CROP  P20 P20_c02.jpg scan_box=807,1949,897,2041 size=685x700
2026-12-03 14:50:38 UTC  APPLY  places=21 changed=10 page_sha256=335758bfc2c1628f3ebbee82b942519fe8e642102de5bf4f93609a72677acd94 answers_sha256=d550386c9674574e97f37cfd0e7ea46e769fd8d494ce36c78fff02d25d6306cb unknown_commands=0
2026-12-03 14:50:38 UTC  DONE  all conditions hold
```
