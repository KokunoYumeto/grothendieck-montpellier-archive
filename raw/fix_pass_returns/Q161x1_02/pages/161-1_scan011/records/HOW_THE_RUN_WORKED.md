# How the run worked: Q161x1_02_161-1_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x1_02_161-1_011

Page: cote 161-1, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 7 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:29:24 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=34
2026-12-02 08:31:02 UTC  CROP  P01 P01_c01.jpg scan_box=651,43,722,85 size=700x414
2026-12-02 08:31:03 UTC  CROP  P02 P02_c01.jpg scan_box=423,76,776,151 size=700x149
2026-12-02 08:31:03 UTC  CROP  P02 P02_c02.jpg scan_box=547,136,843,216 size=700x189
2026-12-02 08:31:03 UTC  CROP  P02 P02_c03.jpg scan_box=555,198,882,286 size=700x188
2026-12-02 08:31:03 UTC  CROP  P05 P05_c01.jpg scan_box=540,487,822,555 size=700x169
2026-12-02 08:31:03 UTC  CROP  P06 P06_c01.jpg scan_box=865,495,940,551 size=700x523
2026-12-02 08:31:03 UTC  CROP  P07 P07_c01.jpg scan_box=1144,470,1369,554 size=700x261
2026-12-02 08:31:03 UTC  CROP  P08 P08_c01.jpg scan_box=163,578,274,632 size=700x341
2026-12-02 08:31:04 UTC  CROP  P09 P09_c01.jpg scan_box=725,573,969,627 size=700x155
2026-12-02 08:31:04 UTC  CROP  P10 P10_c01.jpg scan_box=525,619,826,674 size=700x128
2026-12-02 08:31:04 UTC  CROP  P11 P11_c01.jpg scan_box=158,672,629,728 size=700x83
2026-12-02 08:31:04 UTC  CROP  P13 P13_c01.jpg scan_box=1215,707,1340,751 size=700x246
2026-12-02 08:31:04 UTC  CROP  P14 P14_c01.jpg scan_box=268,764,465,815 size=700x181
2026-12-02 08:31:04 UTC  CROP  P15 P15_c01.jpg scan_box=1113,757,1349,815 size=700x172
2026-12-02 08:31:04 UTC  CROP  P16 P16_c01.jpg scan_box=491,794,728,853 size=700x174
2026-12-02 08:31:05 UTC  CROP  P16 P16_c02.jpg scan_box=499,821,800,917 size=700x223
2026-12-02 08:31:05 UTC  CROP  P18 P18_c01.jpg scan_box=979,1023,1172,1095 size=700x261
2026-12-02 08:31:05 UTC  CROP  P21 P21_c01.jpg scan_box=182,1196,367,1297 size=700x382
2026-12-02 08:31:05 UTC  CROP  P21 P21_c02.jpg scan_box=389,1190,657,1319 size=700x337
2026-12-02 08:31:05 UTC  CROP  P22 P22_c01.jpg scan_box=380,1350,458,1397 size=700x422
2026-12-02 08:31:05 UTC  CROP  P23 P23_c01.jpg scan_box=510,1349,657,1406 size=700x271
2026-12-02 08:31:05 UTC  CROP  P24 P24_c01.jpg scan_box=193,1408,335,1466 size=700x286
2026-12-02 08:31:06 UTC  CROP  P25 P25_c01.jpg scan_box=391,1402,677,1456 size=700x132
2026-12-02 08:31:06 UTC  CROP  P27 P27_c01.jpg scan_box=507,1478,662,1531 size=700x239
2026-12-02 08:31:06 UTC  CROP  P28 P28_c01.jpg scan_box=1158,1478,1300,1539 size=700x301
2026-12-02 08:31:06 UTC  CROP  P29 P29_c01.jpg scan_box=610,1531,783,1585 size=700x218
2026-12-02 08:31:06 UTC  CROP  P30 P30_c01.jpg scan_box=660,1563,824,1612 size=700x209
2026-12-02 08:31:06 UTC  CROP  P31 P31_c01.jpg scan_box=883,1567,1017,1620 size=700x277
2026-12-02 08:31:07 UTC  CROP  P32 P32_c01.jpg scan_box=1231,1601,1352,1650 size=700x283
2026-12-02 08:31:07 UTC  CROP  P34 P34_c01.jpg scan_box=168,1685,623,1745 size=700x92
2026-12-02 08:31:07 UTC  CROP  P35 P35_c01.jpg scan_box=1221,1686,1346,1742 size=700x314
2026-12-02 08:32:23 UTC  READINGS  places=27 letters=53 seen_sha256=989653eaff68abf4c6b615a8f23d0bbd074b914eb25bb50e47ecbfe6e6eaa038
2026-12-02 08:34:29 UTC  CROP  P02 P02_c04.jpg scan_box=694,196,772,244 size=700x431
2026-12-02 08:36:34 UTC  APPLY  places=27 changed=10 page_sha256=c063e9a5757a20f00e6c8a5d3b7bffd66fca3af43affdb6525fb20d98b387094 answers_sha256=36fa60f25ae778e285bb7af48ba7e607af1902ce5f90882688d9959023fd5365 unknown_commands=0
2026-12-02 08:36:34 UTC  DONE  all conditions hold
2026-12-02 09:03:09 UTC  DONE  all conditions hold
```
