# How the run worked: Q85_16_85_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_16_85_090

Page: cote 85, scan 90. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:54:38 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=27
2026-12-02 11:55:47 UTC  CROP  P01 P01_c01.jpg scan_box=898,55,1009,140 size=700x536
2026-12-02 11:55:47 UTC  CROP  P03 P03_c01.jpg scan_box=384,131,609,208 size=700x240
2026-12-02 11:55:47 UTC  CROP  P04 P04_c01.jpg scan_box=620,139,805,224 size=700x322 on=G02
2026-12-02 11:55:47 UTC  CROP  P05 P05_c01.jpg scan_box=523,254,872,482 size=700x457
2026-12-02 11:55:47 UTC  CROP  P05 P05_c02.jpg scan_box=877,192,1409,336 size=700x189
2026-12-02 11:55:48 UTC  CROP  P05 P05_c03.jpg scan_box=972,462,1391,566 size=700x174
2026-12-02 11:55:48 UTC  CROP  P06 P06_c01.jpg scan_box=604,601,855,679 size=700x218
2026-12-02 11:55:48 UTC  CROP  P11 P11_c01.jpg scan_box=810,1073,930,1158 size=700x496
2026-12-02 11:55:48 UTC  CROP  P14 P14_c01.jpg scan_box=1073,1157,1163,1222 size=700x506
2026-12-02 11:55:48 UTC  CROP  P15 P15_c01.jpg scan_box=384,1199,1075,1265 size=700x67 on=G05
2026-12-02 11:55:49 UTC  CROP  P17 P17_c01.jpg scan_box=618,1256,850,1350 size=700x284
2026-12-02 11:55:49 UTC  CROP  P18 P18_c01.jpg scan_box=1292,1252,1662,1340 size=700x166
2026-12-02 11:55:49 UTC  CROP  P19 P19_c01.jpg scan_box=634,1469,751,1566 size=700x580
2026-12-02 11:55:49 UTC  CROP  P20 P20_c01.jpg scan_box=1300,1479,1567,1559 size=700x210
2026-12-02 11:55:49 UTC  CROP  P21 P21_c01.jpg scan_box=1245,1575,1340,1671 size=693x700
2026-12-02 11:55:50 UTC  CROP  P24 P24_c01.jpg scan_box=913,1972,1041,2052 size=700x438
2026-12-02 11:55:50 UTC  CROP  P25 P25_c01.jpg scan_box=339,2179,547,2271 size=700x310
2026-12-02 11:55:50 UTC  CROP  P26 P26_c01.jpg scan_box=911,2169,1118,2276 size=700x362
2026-12-02 11:55:50 UTC  CROP  P27 P27_c01.jpg scan_box=1321,2139,1463,2246 size=700x527
2026-12-02 11:55:50 UTC  CROP  X01 X01_c01.jpg scan_box=1053,1747,1144,1795 size=700x369 on=G06
2026-12-02 11:56:43 UTC  READINGS  places=16 letters=31 seen_sha256=f1815ec6742ecd2047adb5cc803823312528820a89bd6d9190c5d1b68edc28b3
2026-12-02 11:58:16 UTC  CROP  X02 X02_c01.jpg scan_box=907,2169,1118,2276 size=700x355 on=G06
2026-12-02 11:59:47 UTC  APPLY  places=16 changed=9 page_sha256=e247920fb151afda3d727437de172689f4355f7580857720198c94bf42b1e8d0 answers_sha256=c28ed843d8084e34cd4c22f5c46a14fe44453302cfdcf5821a6f31f724283dba unknown_commands=0
2026-12-02 11:59:47 UTC  DONE  all conditions hold
2026-12-02 12:07:19 UTC  DONE  all conditions hold
```
