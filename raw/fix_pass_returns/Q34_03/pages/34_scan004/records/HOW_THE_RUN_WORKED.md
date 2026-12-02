# How the run worked: Q34_03_34_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_03_34_004

Page: cote 34, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:29:56 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=28
2026-12-02 11:31:13 UTC  CROP  P01 P01_c01.jpg scan_box=291,39,420,121 size=700x445
2026-12-02 11:31:14 UTC  CROP  P02 P02_c01.jpg scan_box=765,53,930,128 size=700x318
2026-12-02 11:31:14 UTC  CROP  P03 P03_c01.jpg scan_box=841,260,1083,317 size=700x165
2026-12-02 11:31:15 UTC  CROP  P04 P04_c01.jpg scan_box=1419,208,1620,307 size=700x345
2026-12-02 11:31:15 UTC  CROP  P05 P05_c01.jpg scan_box=201,367,365,423 size=700x239
2026-12-02 11:31:16 UTC  CROP  P06 P06_c01.jpg scan_box=943,407,1123,532 size=700x486
2026-12-02 11:31:16 UTC  CROP  P06 P06_c02.jpg scan_box=1159,426,1240,505 size=700x683
2026-12-02 11:31:17 UTC  CROP  P07 P07_c01.jpg scan_box=198,568,447,627 size=700x166
2026-12-02 11:31:17 UTC  CROP  P08 P08_c01.jpg scan_box=339,625,521,725 size=700x385
2026-12-02 11:31:17 UTC  CROP  P10 P10_c01.jpg scan_box=528,723,750,816 size=700x293
2026-12-02 11:31:18 UTC  CROP  P13 P13_c01.jpg scan_box=983,818,1069,875 size=700x464
2026-12-02 11:31:18 UTC  CROP  P14 P14_c01.jpg scan_box=1186,796,1303,876 size=700x479
2026-12-02 11:31:19 UTC  CROP  P15 P15_c01.jpg scan_box=1446,813,1636,954 size=700x519
2026-12-02 11:31:19 UTC  CROP  P17 P17_c01.jpg scan_box=1236,1189,1325,1262 size=700x574
2026-12-02 11:31:20 UTC  CROP  P18 P18_c01.jpg scan_box=662,1312,776,1375 size=700x387
2026-12-02 11:31:20 UTC  CROP  P20 P20_c01.jpg scan_box=580,1369,879,1467 size=700x229
2026-12-02 11:31:20 UTC  CROP  P21 P21_c01.jpg scan_box=921,1452,1061,1548 size=700x480
2026-12-02 11:31:21 UTC  CROP  P21 P21_c02.jpg scan_box=1262,1448,1431,1531 size=700x344
2026-12-02 11:31:21 UTC  CROP  P24 P24_c01.jpg scan_box=1056,1697,1258,1770 size=700x253
2026-12-02 11:31:22 UTC  CROP  P25 P25_c01.jpg scan_box=559,1820,917,1889 size=700x135
2026-12-02 11:31:22 UTC  CROP  P26 P26_c01.jpg scan_box=1087,1810,1208,1861 size=700x295
2026-12-02 11:31:23 UTC  CROP  P27 P27_c01.jpg scan_box=475,1907,684,1963 size=700x188
2026-12-02 11:33:38 UTC  READINGS  places=20 letters=37 seen_sha256=342ece04470a8c018288406509a2a1269c22f3d5a5796f50be85b6eca5fe262e
2026-12-02 11:35:57 UTC  CROP  X01 X01_c01.jpg scan_box=675,1561,855,1628 size=700x261 on=G04
2026-12-02 11:35:57 UTC  CROP  P20 P20_c02.jpg scan_box=460,1374,871,1464 size=700x153
2026-12-02 11:38:07 UTC  APPLY  places=20 changed=9 page_sha256=3795b5bff32dadd6756c40f6724fea5f5e89f0016d6cdc133895492a636fd746 answers_sha256=8e84cd6b5388622a39700bcd81d01dbe2f9475923b7e313295d86b12cff09348 unknown_commands=0
2026-12-02 11:38:08 UTC  DONE  all conditions hold
2026-12-02 11:39:29 UTC  APPLY  places=20 changed=9 page_sha256=5b45796f0e39202601f49f383acc2ecd23cfa0ab01820200d030a15e29637986 answers_sha256=6e6d0d8dcd7edf2f982c8684bc0b7e6d78ea7c1a9cc21d721d060cd09800da44 unknown_commands=0
2026-12-02 11:39:29 UTC  DONE  all conditions hold
2026-12-02 12:13:04 UTC  DONE  all conditions hold
2026-12-02 12:13:18 UTC  DONE  all conditions hold
2026-12-02 12:13:41 UTC  DONE  all conditions hold
```
