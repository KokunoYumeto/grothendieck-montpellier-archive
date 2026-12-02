# How the run worked: Q98_04_98_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_04_98_028

Page: cote 98, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 24 |
| low | 8 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 18 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:23:05 UTC  PLACES  places=34 pictures=5 his=0 placed_by_map=45
2026-12-02 08:24:32 UTC  CROP  P02 P02_c01.jpg scan_box=211,183,286,265 size=640x700
2026-12-02 08:24:32 UTC  CROP  P03 P03_c01.jpg scan_box=445,187,558,253 size=700x409
2026-12-02 08:24:32 UTC  CROP  P05 P05_c01.jpg scan_box=829,188,1000,257 size=700x282
2026-12-02 08:24:32 UTC  CROP  P07 P07_c01.jpg scan_box=1295,278,1562,361 size=700x218
2026-12-02 08:24:32 UTC  CROP  P08 P08_c01.jpg scan_box=233,431,325,499 size=700x517
2026-12-02 08:24:32 UTC  CROP  P09 P09_c01.jpg scan_box=1281,425,1363,508 size=692x700
2026-12-02 08:24:32 UTC  CROP  P10 P10_c01.jpg scan_box=349,502,693,564 size=700x126
2026-12-02 08:24:33 UTC  CROP  P11 P11_c01.jpg scan_box=904,490,1050,556 size=700x316
2026-12-02 08:24:33 UTC  CROP  P12 P12_c01.jpg scan_box=496,577,634,629 size=700x264
2026-12-02 08:24:33 UTC  CROP  P13 P13_c01.jpg scan_box=959,546,1537,622 size=700x92
2026-12-02 08:24:33 UTC  CROP  P14 P14_c01.jpg scan_box=771,622,894,690 size=700x387
2026-12-02 08:24:33 UTC  CROP  P15 P15_c01.jpg scan_box=1042,604,1158,699 size=700x573
2026-12-02 08:24:33 UTC  CROP  P16 P16_c01.jpg scan_box=238,776,320,834 size=700x495
2026-12-02 08:24:33 UTC  CROP  P17 P17_c01.jpg scan_box=1303,799,1399,869 size=700x510
2026-12-02 08:24:34 UTC  CROP  P18 P18_c01.jpg scan_box=596,877,729,947 size=700x368
2026-12-02 08:25:01 UTC  CROP  P19 P19_c01.jpg scan_box=1329,947,1404,1016 size=700x644
2026-12-02 08:25:01 UTC  CROP  P20 P20_c01.jpg scan_box=333,1024,515,1086 size=700x238
2026-12-02 08:25:01 UTC  CROP  P21 P21_c01.jpg scan_box=700,1041,1144,1113 size=700x114
2026-12-02 08:25:02 UTC  CROP  P21 P21_c02.jpg scan_box=787,1048,869,1106 size=700x495
2026-12-02 08:25:02 UTC  CROP  P22 P22_c01.jpg scan_box=347,1120,467,1174 size=700x315
2026-12-02 08:25:02 UTC  CROP  P23 P23_c01.jpg scan_box=801,1117,876,1182 size=700x607
2026-12-02 08:25:02 UTC  CROP  P25 P25_c01.jpg scan_box=1212,1099,1667,1210 size=700x171
2026-12-02 08:25:02 UTC  CROP  P27 P27_c01.jpg scan_box=1096,1272,1179,1333 size=700x514
2026-12-02 08:25:02 UTC  CROP  P29 P29_c01.jpg scan_box=940,1446,1037,1526 size=700x577
2026-12-02 08:25:02 UTC  CROP  P31 P31_c01.jpg scan_box=497,1544,662,1611 size=700x284
2026-12-02 08:25:03 UTC  CROP  P34 P34_c01.jpg scan_box=537,1786,626,1855 size=700x543
2026-12-02 08:25:03 UTC  CROP  P36 P36_c01.jpg scan_box=492,1874,582,1936 size=700x482
2026-12-02 08:25:03 UTC  CROP  P37 P37_c01.jpg scan_box=398,1949,894,2022 size=700x103
2026-12-02 08:25:03 UTC  CROP  P38 P38_c01.jpg scan_box=1423,1970,1645,2062 size=700x290
2026-12-02 08:25:03 UTC  CROP  P39 P39_c01.jpg scan_box=831,2012,976,2080 size=700x328
2026-12-02 08:25:03 UTC  CROP  P40 P40_c01.jpg scan_box=1081,2023,1357,2087 size=700x162
2026-12-02 08:25:03 UTC  CROP  P42 P42_c01.jpg scan_box=1448,2035,1515,2095 size=700x627
2026-12-02 08:25:04 UTC  CROP  P44 P44_c01.jpg scan_box=389,2080,511,2132 size=700x298
2026-12-02 08:25:30 UTC  CROP  P17 P17_c02.jpg scan_box=1119,792,1399,868 size=700x190
2026-12-02 08:27:00 UTC  READINGS  places=34 letters=66 seen_sha256=2861c8c72617beb2b66970f83830afbb0d0473bb11646cd17454d0cd1cda9f2b
2026-12-02 08:29:07 UTC  CROP  P34 P34_c02.jpg scan_box=387,1796,476,1855 size=700x464
2026-12-02 08:29:07 UTC  CROP  P36 P36_c02.jpg scan_box=387,1881,462,1934 size=700x495
2026-12-02 08:29:07 UTC  CROP  X01 X01_c01.jpg scan_box=873,684,957,748 size=700x533 on=G02
2026-12-02 08:30:43 UTC  APPLY  places=34 changed=15 page_sha256=9e6c26b3cea8caeee15e92f975fe87a2b8856146461f1bc18402dbbd3fec0284 answers_sha256=15a7e043a2a1bfc9ee063778e5ea281f8de216295bcbcb83026adfb769440076 unknown_commands=0
2026-12-02 08:30:43 UTC  DONE  all conditions hold
2026-12-02 09:02:42 UTC  APPLY  places=34 changed=15 page_sha256=9e6c26b3cea8caeee15e92f975fe87a2b8856146461f1bc18402dbbd3fec0284 answers_sha256=4ddff910aea8e57054c8f3877ced13512e14d916caa6a8c96284b9b4e6ac57f4 unknown_commands=0
2026-12-02 09:02:43 UTC  DONE  all conditions hold
2026-12-02 09:07:40 UTC  DONE  all conditions hold
```
