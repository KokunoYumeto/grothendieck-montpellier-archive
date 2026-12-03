# How the run worked: Q156x8_05_156-8_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_05_156-8_027

Page: cote 156-8, scan 27. Written by tools/done.py from out/progress.log, 2026-12-03 12:08:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 20 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 9 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:59:11 UTC  PLACES  places=26 pictures=7 his=0 placed_by_map=27
2026-12-03 12:00:17 UTC  CROP  P02 P02_c01.jpg scan_box=820,246,986,362 size=700x489
2026-12-03 12:00:17 UTC  CROP  P02 P02_c02.jpg scan_box=1153,198,1391,283 size=700x250
2026-12-03 12:00:17 UTC  CROP  P02 P02_c03.jpg scan_box=1394,198,1656,321 size=700x329
2026-12-03 12:00:17 UTC  CROP  P02 P02_c04.jpg scan_box=1170,315,1651,391 size=700x111
2026-12-03 12:00:17 UTC  CROP  P05 P05_c01.jpg scan_box=1266,534,1458,623 size=700x324
2026-12-03 12:00:17 UTC  CROP  P06 P06_c01.jpg scan_box=1050,672,1311,743 size=700x190
2026-12-03 12:00:18 UTC  CROP  P07 P07_c01.jpg scan_box=1063,725,1396,789 size=700x135
2026-12-03 12:00:18 UTC  CROP  P08 P08_c01.jpg scan_box=833,780,1179,867 size=700x176
2026-12-03 12:00:18 UTC  CROP  P09 P09_c01.jpg scan_box=284,934,696,1025 size=700x155
2026-12-03 12:00:18 UTC  CROP  P10 P10_c01.jpg scan_box=1090,913,1347,1006 size=700x253
2026-12-03 12:00:18 UTC  CROP  P11 P11_c01.jpg scan_box=851,1001,1074,1070 size=700x217
2026-12-03 12:00:18 UTC  CROP  P12 P12_c01.jpg scan_box=518,1094,915,1160 size=700x116
2026-12-03 12:00:18 UTC  CROP  P13 P13_c01.jpg scan_box=310,1186,616,1280 size=700x215
2026-12-03 12:00:18 UTC  CROP  P14 P14_c01.jpg scan_box=679,1184,731,1259 size=485x700
2026-12-03 12:00:19 UTC  CROP  P15 P15_c01.jpg scan_box=922,1241,1011,1347 size=588x700
2026-12-03 12:00:19 UTC  CROP  P16 P16_c01.jpg scan_box=1033,1237,1152,1315 size=700x459
2026-12-03 12:00:19 UTC  CROP  P17 P17_c01.jpg scan_box=1185,1317,1384,1380 size=700x222
2026-12-03 12:00:19 UTC  CROP  P18 P18_c01.jpg scan_box=1436,1297,1533,1393 size=700x693
2026-12-03 12:00:19 UTC  CROP  P21 P21_c01.jpg scan_box=372,1660,699,1743 size=700x178
2026-12-03 12:00:19 UTC  CROP  P22 P22_c01.jpg scan_box=924,1630,1331,1730 size=700x172
2026-12-03 12:00:19 UTC  CROP  P23 P23_c01.jpg scan_box=311,1751,617,1875 size=700x284
2026-12-03 12:00:20 UTC  CROP  P23 P23_c02.jpg scan_box=311,1894,821,1975 size=700x111
2026-12-03 12:00:20 UTC  CROP  P23 P23_c03.jpg scan_box=1033,1900,1206,1978 size=700x316
2026-12-03 12:00:20 UTC  CROP  P24 P24_c01.jpg scan_box=749,2049,835,2115 size=700x537
2026-12-03 12:00:20 UTC  CROP  P27 P27_c01.jpg scan_box=880,2155,1570,2291 size=700x138
2026-12-03 12:00:20 UTC  CROP  P28 P28_c01.jpg scan_box=63,752,628,911 size=700x197 on=G03
2026-12-03 12:00:20 UTC  CROP  P29 P29_c01.jpg scan_box=1334,1694,1628,1894 size=700x476 on=G06
2026-12-03 12:02:31 UTC  CROP  P23 P23_c04.jpg scan_box=316,1908,430,1976 size=700x418
2026-12-03 12:02:31 UTC  CROP  P23 P23_c05.jpg scan_box=912,1826,1031,1907 size=700x476
2026-12-03 12:02:31 UTC  CROP  X01 X01_c01.jpg scan_box=924,1089,1124,1155 size=700x231 on=G04
2026-12-03 12:03:36 UTC  READINGS  places=26 letters=52 seen_sha256=4f5b3e25ae9b8b1990b4967f34ee2e4e82634664055e3a42e6e4d3f1eac39049
2026-12-03 12:05:45 UTC  CROP  X02 X02_c01.jpg scan_box=1104,2217,1345,2306 size=700x259 on=G07
2026-12-03 12:07:31 UTC  APPLY-STOPPED  out/extra.tsv, row 3: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 12:07:43 UTC  APPLY  places=26 changed=16 page_sha256=175f9478fe2b8afe1cb64325ad5c33dfb52569326369c26673495c022905f4d3 answers_sha256=d38904de256b0dccbc6af744670d76ec910e8fdb17f764cd2689e3c95f2a8634 unknown_commands=0
2026-12-03 12:07:43 UTC  DONE-NOT-YET  1 missing
2026-12-03 12:08:01 UTC  CROP  X03 X03_c01.jpg scan_box=256,1436,325,1603 size=289x700 on=G05
2026-12-03 12:08:02 UTC  APPLY  places=26 changed=16 page_sha256=175f9478fe2b8afe1cb64325ad5c33dfb52569326369c26673495c022905f4d3 answers_sha256=d38904de256b0dccbc6af744670d76ec910e8fdb17f764cd2689e3c95f2a8634 unknown_commands=0
2026-12-03 12:08:02 UTC  DONE  all conditions hold
```
