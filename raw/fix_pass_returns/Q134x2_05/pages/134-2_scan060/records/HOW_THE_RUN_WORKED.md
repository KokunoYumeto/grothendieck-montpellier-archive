# How the run worked: Q134x2_05_134-2_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_05_134-2_060

Page: cote 134-2, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 12:54:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 21 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:12:56 UTC  PLACES  places=24 pictures=8 his=1 placed_by_map=43
2026-12-02 12:14:11 UTC  CROP  P01 P01_c01.jpg scan_box=788,143,893,202 size=700x393
2026-12-02 12:14:12 UTC  CROP  P05 P05_c01.jpg scan_box=833,338,975,405 size=700x330
2026-12-02 12:14:12 UTC  CROP  P09 P09_c01.jpg scan_box=1362,548,1488,601 size=700x294
2026-12-02 12:14:12 UTC  CROP  P11 P11_c01.jpg scan_box=637,681,719,735 size=700x461
2026-12-02 12:14:12 UTC  CROP  P12 P12_c01.jpg scan_box=657,678,726,748 size=690x700
2026-12-02 12:14:13 UTC  CROP  P14 P14_c01.jpg scan_box=1220,657,1583,735 size=700x150
2026-12-02 12:14:13 UTC  CROP  P15 P15_c01.jpg scan_box=318,729,876,806 size=700x97
2026-12-02 12:14:13 UTC  CROP  P16 P16_c01.jpg scan_box=1451,885,1553,933 size=700x329
2026-12-02 12:14:13 UTC  CROP  P17 P17_c01.jpg scan_box=1453,887,1600,937 size=700x238
2026-12-02 12:14:14 UTC  CROP  P19 P19_c01.jpg scan_box=1211,1010,1285,1069 size=700x558
2026-12-02 12:14:14 UTC  CROP  P20 P20_c01.jpg scan_box=1106,1080,1184,1132 size=700x467
2026-12-02 12:14:14 UTC  CROP  P21 P21_c01.jpg scan_box=1542,1081,1617,1136 size=700x513
2026-12-02 12:14:14 UTC  CROP  P22 P22_c01.jpg scan_box=367,1146,443,1212 size=700x608
2026-12-02 12:14:15 UTC  CROP  P23 P23_c01.jpg scan_box=441,1141,550,1214 size=700x469
2026-12-02 12:14:15 UTC  CROP  P28 P28_c01.jpg scan_box=817,1419,895,1468 size=700x440
2026-12-02 12:14:15 UTC  CROP  P29 P29_c01.jpg scan_box=786,1418,900,1467 size=700x301
2026-12-02 12:14:15 UTC  CROP  P31 P31_c01.jpg scan_box=1032,1484,1145,1558 size=700x458
2026-12-02 12:14:16 UTC  CROP  P32 P32_c01.jpg scan_box=1053,1489,1163,1559 size=700x445
2026-12-02 12:14:16 UTC  CROP  P33 P33_c01.jpg scan_box=1074,1458,1389,1538 size=700x178
2026-12-02 12:14:16 UTC  CROP  P34 P34_c01.jpg scan_box=1004,1756,1094,1806 size=700x389
2026-12-02 12:14:16 UTC  CROP  P35 P35_c01.jpg scan_box=1011,1758,1095,1806 size=700x400
2026-12-02 12:14:17 UTC  CROP  P38 P38_c01.jpg scan_box=563,1884,636,1950 size=700x633
2026-12-02 12:14:17 UTC  CROP  P42 P42_c01.jpg scan_box=1490,2079,1646,2145 size=700x296
2026-12-02 12:14:17 UTC  CROP  P43 P43_c01.jpg scan_box=512,2157,649,2211 size=700x276
2026-12-02 12:16:06 UTC  READINGS  places=24 letters=47 seen_sha256=17c90fdb244629600aa93ba35599716e52b0ab069f78eb26a95bfb466a33a4ce
2026-12-02 12:18:32 UTC  CROP  X01 X01_c01.jpg scan_box=1450,883,1601,939 size=700x260 on=G04
2026-12-02 12:18:32 UTC  CROP  X02 X02_c01.jpg scan_box=1224,2098,1307,2160 size=700x523 on=G08
2026-12-02 12:20:09 UTC  APPLY  places=24 changed=13 page_sha256=1681ed839b830044f05705bcebbb6706ec8ca816b76d06a4d6aa9c78923e542d answers_sha256=8190d7c514eba595d6ed47e8e257983cb303ddd5128aa01deda7c1e0da3075b6 unknown_commands=0
2026-12-02 12:20:10 UTC  DONE  all conditions hold
2026-12-02 12:45:49 UTC  APPLY  places=24 changed=13 page_sha256=7d7ed0223cd542a4e245a9f1b314f33ca964186858345a2452fd06a5f01d71d2 answers_sha256=af4eaadb888bbc3d66191836bb5aa9f412adf9b064a09adfb4893281d97a3a82 unknown_commands=0
2026-12-02 12:45:49 UTC  DONE  all conditions hold
2026-12-02 12:49:46 UTC  APPLY  places=24 changed=14 page_sha256=671f9225276c8256c47c1abe1af4ff7e05a239ebc4f360f795d5a8cf7ddbb1d7 answers_sha256=0e0b152eebe9836e7effa34f542b585194be6ad413bc7aee06e338eb718c3add unknown_commands=0
2026-12-02 12:49:46 UTC  DONE  all conditions hold
2026-12-02 12:54:06 UTC  DONE  all conditions hold
```
