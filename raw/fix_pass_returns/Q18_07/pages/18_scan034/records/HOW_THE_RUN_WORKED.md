# How the run worked: Q18_07_18_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_07_18_034

Page: cote 18, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 25 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 16 |
| kept, without a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:17:49 UTC  PLACES  places=32 pictures=6 his=0 placed_by_map=35
2026-12-02 08:18:27 UTC  CROP  P01 P01_c01.jpg scan_box=703,87,780,145 size=700x527
2026-12-02 08:18:27 UTC  CROP  P05 P05_c01.jpg scan_box=792,253,1051,345 size=700x249
2026-12-02 08:18:27 UTC  CROP  P06 P06_c01.jpg scan_box=948,248,1026,341 size=587x700
2026-12-02 08:18:28 UTC  CROP  P07 P07_c01.jpg scan_box=328,340,383,405 size=592x700
2026-12-02 08:18:28 UTC  CROP  P08 P08_c01.jpg scan_box=716,347,803,426 size=700x636
2026-12-02 08:18:28 UTC  CROP  P09 P09_c01.jpg scan_box=744,322,937,402 size=700x290
2026-12-02 08:18:28 UTC  CROP  P10 P10_c01.jpg scan_box=1432,321,1666,412 size=700x272
2026-12-02 08:18:28 UTC  CROP  P15 P15_c01.jpg scan_box=1415,465,1490,528 size=700x588 on=G01
2026-12-02 08:18:28 UTC  CROP  P16 P16_c01.jpg scan_box=230,502,526,565 size=700x149
2026-12-02 08:18:29 UTC  CROP  P19 P19_c01.jpg scan_box=525,666,739,777 size=700x363
2026-12-02 08:18:29 UTC  CROP  P19 P19_c02.jpg scan_box=729,713,1422,779 size=700x67
2026-12-02 08:18:29 UTC  CROP  P20 P20_c01.jpg scan_box=661,779,1158,844 size=700x92
2026-12-02 08:18:29 UTC  CROP  P21 P21_c01.jpg scan_box=1392,755,1642,830 size=700x210
2026-12-02 08:18:29 UTC  CROP  P23 P23_c01.jpg scan_box=467,1028,580,1093 size=700x403
2026-12-02 08:18:29 UTC  CROP  P24 P24_c01.jpg scan_box=1178,984,1572,1056 size=700x128
2026-12-02 08:18:29 UTC  CROP  P28 P28_c01.jpg scan_box=597,1358,688,1447 size=700x685
2026-12-02 08:18:30 UTC  CROP  P29 P29_c01.jpg scan_box=765,1525,933,1607 size=700x342
2026-12-02 08:18:30 UTC  CROP  P30 P30_c01.jpg scan_box=741,1606,1083,1714 size=700x221
2026-12-02 08:18:30 UTC  CROP  P31 P31_c01.jpg scan_box=503,1718,736,1817 size=700x297
2026-12-02 08:18:30 UTC  CROP  P31 P31_c02.jpg scan_box=764,1714,973,1807 size=700x311
2026-12-02 08:18:30 UTC  CROP  P31 P31_c03.jpg scan_box=1216,1715,1663,1833 size=700x185
2026-12-02 08:18:30 UTC  CROP  P34 P34_c01.jpg scan_box=627,1910,1025,1996 size=700x151
2026-12-02 08:18:31 UTC  CROP  P34 P34_c02.jpg scan_box=1164,1887,1452,1970 size=700x202
2026-12-02 08:18:31 UTC  CROP  P35 P35_c01.jpg scan_box=1427,1989,1517,2058 size=700x537
2026-12-02 08:18:31 UTC  CROP  P36 P36_c01.jpg scan_box=45,1586,156,2013 size=182x700 on=page.jpg
2026-12-02 08:18:31 UTC  CROP  P36 P36_c02.jpg scan_box=49,1141,164,1617 size=169x700 on=page.jpg
2026-12-02 08:18:31 UTC  CROP  P36 P36_c03.jpg scan_box=49,669,160,1180 size=152x700 on=page.jpg
2026-12-02 08:18:32 UTC  CROP  P37 P37_c01.jpg scan_box=49,536,167,708 size=480x700 on=page.jpg
2026-12-02 08:19:28 UTC  CROP  P36 P36_c04.jpg scan_box=11,1575,99,2043 size=132x700 on=page.jpg
2026-12-02 08:19:28 UTC  CROP  P37 P37_c02.jpg scan_box=68,1415,171,1838 size=170x700 on=page.jpg
2026-12-02 08:19:46 UTC  CROP  P36 P36_c05.jpg scan_box=11,1324,167,1655 size=330x700 on=page.jpg
2026-12-02 08:21:03 UTC  READINGS  places=32 letters=63 seen_sha256=63d985781b164471bbe1399029bd6c71563c0c2bd6d721fb9d70d1fb055935e3
2026-12-02 08:22:09 UTC  CROP  P19 P19_c03.jpg scan_box=785,663,977,728 size=700x237
2026-12-02 08:22:09 UTC  CROP  P36 P36_c06.jpg scan_box=119,986,167,1079 size=361x700 on=G03
2026-12-02 08:22:46 UTC  CROP  X01 X01_c01.jpg scan_box=579,479,644,526 size=700x506 on=G01
2026-12-02 08:22:46 UTC  CROP  X02 X02_c01.jpg scan_box=458,1269,537,1346 size=700x682 on=G04
2026-12-02 08:24:12 UTC  APPLY  places=32 changed=8 page_sha256=5d460ffefc1085f146697627f1157647c90dda1e5ff7e0fcdead287d99b25337 answers_sha256=18e02b7cf3f7636f67bd5eb752f9460f24efa13fb0af47d549ada3f915203494 unknown_commands=0
2026-12-02 08:24:12 UTC  DONE  all conditions hold
2026-12-02 08:47:49 UTC  APPLY  places=32 changed=8 page_sha256=5d460ffefc1085f146697627f1157647c90dda1e5ff7e0fcdead287d99b25337 answers_sha256=9871fcd03638e03bb7e4c690a2e1342d6e98050649420086f433424b90cf00db unknown_commands=0
2026-12-02 08:47:49 UTC  DONE  all conditions hold
2026-12-02 08:55:04 UTC  DONE  all conditions hold
```
