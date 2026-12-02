# How the run worked: Q22_02_22_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_02_22_012

Page: cote 22, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 12 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 16 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 1 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: P42 (none (G06 x1.00)).

## The log

```
2026-12-02 11:35:30 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=45
2026-12-02 11:37:43 UTC  CROP  P01 P01_c01.jpg scan_box=395,217,443,285 size=494x700
2026-12-02 11:37:44 UTC  CROP  P04 P04_c01.jpg scan_box=256,374,320,434 size=700x656
2026-12-02 11:37:44 UTC  CROP  P05 P05_c01.jpg scan_box=1110,375,1159,422 size=700x671
2026-12-02 11:37:44 UTC  CROP  P07 P07_c01.jpg scan_box=1416,375,1644,425 size=700x154
2026-12-02 11:37:44 UTC  CROP  P08 P08_c01.jpg scan_box=449,455,671,513 size=700x183
2026-12-02 11:37:44 UTC  CROP  P09 P09_c01.jpg scan_box=265,516,334,566 size=700x507
2026-12-02 11:37:44 UTC  CROP  P10 P10_c01.jpg scan_box=360,515,611,566 size=700x142
2026-12-02 11:37:45 UTC  CROP  P11 P11_c01.jpg scan_box=809,498,1079,572 size=700x192
2026-12-02 11:37:45 UTC  CROP  P12 P12_c01.jpg scan_box=1066,489,1281,567 size=700x254
2026-12-02 11:37:45 UTC  CROP  P13 P13_c01.jpg scan_box=366,558,440,604 size=700x435
2026-12-02 11:37:45 UTC  CROP  P13 P13_c02.jpg scan_box=1050,560,1147,607 size=700x339
2026-12-02 11:37:45 UTC  CROP  P14 P14_c01.jpg scan_box=271,585,334,634 size=700x544
2026-12-02 11:37:45 UTC  CROP  P15 P15_c01.jpg scan_box=614,587,1145,631 size=700x58
2026-12-02 11:37:45 UTC  CROP  P16 P16_c01.jpg scan_box=277,652,334,712 size=665x700
2026-12-02 11:37:46 UTC  CROP  P20 P20_c01.jpg scan_box=913,724,999,776 size=700x423
2026-12-02 11:37:46 UTC  CROP  P21 P21_c01.jpg scan_box=1360,880,1435,940 size=700x560
2026-12-02 11:37:46 UTC  CROP  P22 P22_c01.jpg scan_box=1165,950,1280,1023 size=700x444
2026-12-02 11:37:46 UTC  CROP  P24 P24_c01.jpg scan_box=298,1236,430,1289 size=700x281
2026-12-02 11:37:46 UTC  CROP  P25 P25_c01.jpg scan_box=372,1311,536,1365 size=700x230
2026-12-02 11:37:47 UTC  CROP  P27 P27_c01.jpg scan_box=448,1456,509,1515 size=700x677 on=G04
2026-12-02 11:37:47 UTC  CROP  P29 P29_c01.jpg scan_box=1186,1534,1250,1585 size=700x558
2026-12-02 11:37:47 UTC  CROP  P30 P30_c01.jpg scan_box=284,1567,768,1617 size=700x72
2026-12-02 11:37:47 UTC  CROP  P32 P32_c01.jpg scan_box=1327,1687,1399,1738 size=700x496
2026-12-02 11:37:47 UTC  CROP  P33 P33_c01.jpg scan_box=218,1751,430,1803 size=700x172
2026-12-02 11:37:47 UTC  CROP  P34 P34_c01.jpg scan_box=471,1754,533,1806 size=700x587
2026-12-02 11:37:48 UTC  CROP  P35 P35_c01.jpg scan_box=904,1760,980,1808 size=700x442
2026-12-02 11:37:48 UTC  CROP  P38 P38_c01.jpg scan_box=1252,1826,1331,1881 size=700x487
2026-12-02 11:37:48 UTC  CROP  P39 P39_c01.jpg scan_box=1460,1827,1531,1881 size=700x532
2026-12-02 11:37:48 UTC  CROP  P41 P41_c01.jpg scan_box=432,2027,489,2080 size=700x651
2026-12-02 11:37:48 UTC  CROP  P45 P45_c01.jpg scan_box=500,2089,559,2146 size=700x676
2026-12-02 11:40:07 UTC  CROP  X01 X01_c01.jpg scan_box=1081,304,1182,372 size=700x471 on=G01
2026-12-02 11:40:07 UTC  READINGS  places=31 letters=60 seen_sha256=9c6d1eca59f06b4740dcc4ee19781ce38b772b73f0273d5b2f625518bbd033ee
2026-12-02 11:42:48 UTC  CROP  P04 P04_c02.jpg scan_box=201,369,322,438 size=700x399
2026-12-02 11:42:48 UTC  CROP  P24 P24_c02.jpg scan_box=1505,1164,1581,1223 size=700x543
2026-12-02 11:44:38 UTC  APPLY  places=31 changed=16 page_sha256=376cd9b18048a7412a546b4f1b7be72595e602c007207e06376ffd871846460c answers_sha256=65323e1ce7da88b47c4347a4e9bac3e5d8f5e50286248576ff3609289d4a72e8 unknown_commands=0
2026-12-02 11:44:38 UTC  DONE  all conditions hold
2026-12-02 12:09:31 UTC  DONE  all conditions hold
```
