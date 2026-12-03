# How the run worked: Q156x8_13_156-8_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_13_156-8_067

Page: cote 156-8, scan 67. Written by tools/done.py from out/progress.log, 2026-12-03 12:15:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 19 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:57:48 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=23
2026-12-03 11:58:51 UTC  CROP  P01 P01_c01.jpg scan_box=273,83,436,158 size=700x322
2026-12-03 11:58:52 UTC  CROP  P02 P02_c01.jpg scan_box=280,281,387,333 size=700x340
2026-12-03 11:58:52 UTC  CROP  P03 P03_c01.jpg scan_box=294,338,467,421 size=700x336
2026-12-03 11:58:52 UTC  CROP  P05 P05_c01.jpg scan_box=951,304,1161,383 size=700x263
2026-12-03 11:58:52 UTC  CROP  P07 P07_c01.jpg scan_box=472,408,678,483 size=700x255
2026-12-03 11:58:52 UTC  CROP  P08 P08_c01.jpg scan_box=1179,375,1418,467 size=700x269
2026-12-03 11:58:52 UTC  CROP  P09 P09_c01.jpg scan_box=927,471,1055,542 size=700x388
2026-12-03 11:58:53 UTC  CROP  P10 P10_c01.jpg scan_box=702,564,921,666 size=700x326
2026-12-03 11:58:53 UTC  CROP  P12 P12_c01.jpg scan_box=559,671,730,753 size=700x336
2026-12-03 11:58:53 UTC  CROP  P13 P13_c01.jpg scan_box=961,640,1173,729 size=700x294
2026-12-03 11:58:53 UTC  CROP  P14 P14_c01.jpg scan_box=1466,627,1615,701 size=700x348
2026-12-03 11:58:53 UTC  CROP  P15 P15_c01.jpg scan_box=923,734,1030,827 size=700x608
2026-12-03 11:58:53 UTC  CROP  P16 P16_c01.jpg scan_box=1000,811,1088,912 size=610x700
2026-12-03 11:58:54 UTC  CROP  P17 P17_c01.jpg scan_box=1214,936,1353,992 size=700x282
2026-12-03 11:58:54 UTC  CROP  P18 P18_c01.jpg scan_box=968,1411,1205,1547 size=700x402
2026-12-03 11:58:54 UTC  CROP  P19 P19_c01.jpg scan_box=653,1674,911,1730 size=700x152
2026-12-03 11:58:54 UTC  CROP  P20 P20_c01.jpg scan_box=1090,1802,1290,1908 size=700x371
2026-12-03 11:58:54 UTC  CROP  P21 P21_c01.jpg scan_box=441,2055,854,2152 size=700x164
2026-12-03 11:58:54 UTC  CROP  P22 P22_c01.jpg scan_box=353,2174,446,2236 size=700x467
2026-12-03 11:58:54 UTC  CROP  P23 P23_c01.jpg scan_box=942,2194,1118,2291 size=700x386
2026-12-03 11:58:55 UTC  CROP  P23 P23_c02.jpg scan_box=1242,2169,1435,2310 size=700x511
2026-12-03 11:58:55 UTC  CROP  P24 P24_c01.jpg scan_box=27,1976,398,2322 size=700x653 on=G06
2026-12-03 11:59:54 UTC  CROP  P24 P24_c02.jpg scan_box=169,1993,381,2197 size=700x674 on=G06
2026-12-03 11:59:54 UTC  CROP  P01 P01_c02.jpg scan_box=675,64,756,140 size=700x657
2026-12-03 12:00:24 UTC  READINGS  places=22 letters=38 seen_sha256=a20a5f7c51af78f6bffa805f769939077cc14d9abc7496a55e8d4c3a881094d2
2026-12-03 12:01:08 UTC  CROP  P20 P20_c02.jpg scan_box=688,1903,787,1983 size=700x566
2026-12-03 12:01:09 UTC  CROP  P23 P23_c03.jpg scan_box=353,2236,451,2330 size=700x671
2026-12-03 12:02:42 UTC  APPLY  places=22 changed=12 page_sha256=a27368395ce5b9266b016820530878c12cd469a8b62028f8cca336d8084e0f92 answers_sha256=8da8d80d4d5846e8341870a657fed5ed0637a4f60713fc68d24ed173e8619610 unknown_commands=0
2026-12-03 12:02:42 UTC  DONE  all conditions hold
2026-12-03 12:15:44 UTC  DONE  all conditions hold
```
