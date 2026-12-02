# How the run worked: P70_03_70_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_03_70_065

Page: cote 70, scan 65. Written by tools/done.py from out/progress.log, 2026-12-02 08:28:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 24 |

| confidence | places |
|---|---|
| high | 28 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:30:22 UTC  PLACES  places=35 pictures=6 his=0 placed_by_map=19
2026-12-01 18:31:26 UTC  CROP  P03 P03_c01.jpg scan_box=1352,181,1578,237 size=700x173
2026-12-01 18:31:27 UTC  CROP  P04 P04_c01.jpg scan_box=802,180,963,235 size=700x239
2026-12-01 18:31:27 UTC  CROP  P04 P04_c02.jpg scan_box=965,238,1300,307 size=700x144
2026-12-01 18:31:27 UTC  CROP  P06 P06_c01.jpg scan_box=658,451,731,510 size=700x566
2026-12-01 18:31:28 UTC  CROP  P07 P07_c01.jpg scan_box=860,436,920,501 size=646x700
2026-12-01 18:31:28 UTC  CROP  P08 P08_c01.jpg scan_box=567,334,625,383 size=700x591
2026-12-01 18:31:28 UTC  CROP  P09 P09_c01.jpg scan_box=636,603,708,678 size=672x700
2026-12-01 18:31:29 UTC  CROP  P14 P14_c01.jpg scan_box=792,453,871,503 size=700x443
2026-12-01 18:31:29 UTC  CROP  P15 P15_c01.jpg scan_box=711,300,812,360 size=700x416
2026-12-01 18:31:30 UTC  CROP  P16 P16_c01.jpg scan_box=797,303,879,373 size=700x598
2026-12-01 18:31:30 UTC  CROP  P17 P17_c01.jpg scan_box=709,356,790,448 size=616x700
2026-12-01 18:31:31 UTC  CROP  P18 P18_c01.jpg scan_box=690,461,801,534 size=700x460
2026-12-01 18:31:31 UTC  CROP  P19 P19_c01.jpg scan_box=773,367,865,451 size=700x639
2026-12-01 18:31:32 UTC  CROP  P20 P20_c01.jpg scan_box=1113,494,1282,562 size=700x282
2026-12-01 18:31:32 UTC  CROP  P21 P21_c01.jpg scan_box=270,729,442,797 size=700x277
2026-12-01 18:31:32 UTC  CROP  P21 P21_c02.jpg scan_box=1161,713,1339,792 size=700x311
2026-12-01 18:31:33 UTC  CROP  P22 P22_c01.jpg scan_box=1066,829,1145,898 size=700x611
2026-12-01 18:31:33 UTC  CROP  P23 P23_c01.jpg scan_box=1376,657,1569,729 size=700x261
2026-12-01 18:31:33 UTC  CROP  P24 P24_c01.jpg scan_box=1451,839,1661,911 size=700x240
2026-12-01 18:31:34 UTC  CROP  P25 P25_c01.jpg scan_box=445,1305,571,1380 size=700x417
2026-12-01 18:31:34 UTC  CROP  P25 P25_c02.jpg scan_box=687,1405,914,1475 size=700x216
2026-12-01 18:31:34 UTC  CROP  P26 P26_c01.jpg scan_box=941,1236,1155,1317 size=700x265
2026-12-01 18:31:35 UTC  CROP  P27 P27_c01.jpg scan_box=1281,1192,1483,1272 size=700x277
2026-12-01 18:31:35 UTC  CROP  P28 P28_c01.jpg scan_box=1145,1033,1300,1112 size=700x357
2026-12-01 18:31:35 UTC  CROP  P29 P29_c01.jpg scan_box=636,1475,830,1560 size=700x307
2026-12-01 18:31:36 UTC  CROP  P29 P29_c02.jpg scan_box=1087,1471,1250,1543 size=700x309
2026-12-01 18:31:36 UTC  CROP  P30 P30_c01.jpg scan_box=1512,1551,1642,1630 size=700x425
2026-12-01 18:31:37 UTC  CROP  P31 P31_c01.jpg scan_box=555,1712,870,1796 size=700x187
2026-12-01 18:31:38 UTC  CROP  P31 P31_c02.jpg scan_box=920,1720,1179,1799 size=700x214
2026-12-01 18:31:39 UTC  CROP  P32 P32_c01.jpg scan_box=1286,1677,1423,1796 size=700x608
2026-12-01 18:31:40 UTC  CROP  P34 P34_c01.jpg scan_box=216,1955,272,2010 size=700x688
2026-12-01 18:31:41 UTC  CROP  P35 P35_c01.jpg scan_box=212,1864,268,1917 size=700x662
2026-12-01 18:31:41 UTC  CROP  P36 P36_c01.jpg scan_box=223,2055,286,2117 size=700x689
2026-12-01 18:31:42 UTC  CROP  P37 P37_c01.jpg scan_box=348,1960,397,2018 size=591x700
2026-12-01 18:31:42 UTC  CROP  P38 P38_c01.jpg scan_box=347,1860,404,1914 size=700x663
2026-12-01 18:31:42 UTC  CROP  P39 P39_c01.jpg scan_box=348,2057,411,2123 size=668x700
2026-12-01 18:31:43 UTC  CROP  P40 P40_c01.jpg scan_box=668,1933,973,2003 size=700x161
2026-12-01 18:31:43 UTC  CROP  P41 P41_c01.jpg scan_box=686,2131,1007,2194 size=700x137
2026-12-01 18:32:29 UTC  CROP  P31 P31_c03.jpg scan_box=210,1663,528,1743 size=700x176
2026-12-01 18:32:30 UTC  CROP  P32 P32_c02.jpg scan_box=1215,1656,1656,1826 size=700x270
2026-12-01 18:32:31 UTC  CROP  P17 P17_c02.jpg scan_box=718,354,785,416 size=700x648
2026-12-01 18:32:32 UTC  CROP  P18 P18_c02.jpg scan_box=799,319,876,435 size=465x700
2026-12-01 18:32:32 UTC  CROP  P19 P19_c02.jpg scan_box=802,531,893,655 size=514x700
2026-12-01 18:33:29 UTC  READINGS  places=35 letters=69 seen_sha256=fbf340a9433d99459714c0d1ace0eaa293f894b458bb8e1314453b1b110e58fd
2026-12-01 18:34:18 UTC  CROP  P16 P16_c02.jpg scan_box=680,398,765,473 size=700x618
2026-12-01 18:34:18 UTC  CROP  P17 P17_c03.jpg scan_box=785,399,837,453 size=674x700
2026-12-01 18:34:19 UTC  CROP  P18 P18_c03.jpg scan_box=725,469,802,528 size=700x536
2026-12-01 18:34:19 UTC  CROP  P19 P19_c03.jpg scan_box=814,576,896,649 size=700x623
2026-12-01 18:34:19 UTC  CROP  P31 P31_c04.jpg scan_box=284,1650,777,1739 size=700x126
2026-12-01 18:36:39 UTC  APPLY  places=35 changed=7 page_sha256=545748d7b81b5cc786fa0657e5abad44c14cca33e30c400975b32b4081b5bee3 answers_sha256=0f26be4fa86466e30771006c6606c5f66294610bb2086a9f1dbbc096169eb331 unknown_commands=0
2026-12-01 18:36:40 UTC  DONE  all conditions hold
2026-12-02 08:23:08 UTC  APPLY  places=35 changed=6 page_sha256=94c41c8132b446083da5e7e48c58ed3b542e430b5d9263bc700fe736a953b853 answers_sha256=de08c28f9ccdd8fe55996e802947e083bbfd2dc698d8ad43f07610167a127cb0 unknown_commands=0
2026-12-02 08:23:08 UTC  DONE  all conditions hold
2026-12-02 08:28:54 UTC  DONE  all conditions hold
```
