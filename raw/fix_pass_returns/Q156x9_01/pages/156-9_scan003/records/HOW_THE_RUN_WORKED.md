# How the run worked: Q156x9_01_156-9_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_01_156-9_003

Page: cote 156-9, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 09:01:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 10 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 24 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:51:27 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=30
2026-12-03 08:52:47 UTC  CROP  P01 P01_c01.jpg scan_box=372,94,583,168 size=700x245
2026-12-03 08:52:47 UTC  CROP  P02 P02_c01.jpg scan_box=1007,49,1188,154 size=700x406
2026-12-03 08:52:47 UTC  CROP  P03 P03_c01.jpg scan_box=1074,94,1180,173 size=700x522
2026-12-03 08:52:47 UTC  CROP  P05 P05_c01.jpg scan_box=374,238,519,317 size=700x381
2026-12-03 08:52:47 UTC  CROP  P06 P06_c01.jpg scan_box=1345,310,1555,388 size=700x260
2026-12-03 08:52:48 UTC  CROP  P07 P07_c01.jpg scan_box=595,529,746,612 size=700x385
2026-12-03 08:52:48 UTC  CROP  P08 P08_c01.jpg scan_box=998,522,1559,617 size=700x119
2026-12-03 08:52:48 UTC  CROP  P09 P09_c01.jpg scan_box=1192,596,1595,676 size=700x139
2026-12-03 08:52:48 UTC  CROP  P10 P10_c01.jpg scan_box=996,657,1181,748 size=700x344
2026-12-03 08:52:48 UTC  CROP  P11 P11_c01.jpg scan_box=1214,666,1376,741 size=700x324
2026-12-03 08:52:48 UTC  CROP  P12 P12_c01.jpg scan_box=299,765,702,866 size=700x175
2026-12-03 08:52:49 UTC  CROP  P13 P13_c01.jpg scan_box=289,849,926,936 size=700x96
2026-12-03 08:52:49 UTC  CROP  P13 P13_c02.jpg scan_box=1000,767,1745,891 size=700x117
2026-12-03 08:52:49 UTC  CROP  P14 P14_c01.jpg scan_box=842,898,1015,986 size=700x356
2026-12-03 08:52:49 UTC  CROP  P15 P15_c01.jpg scan_box=1062,869,1297,986 size=700x349
2026-12-03 08:52:49 UTC  CROP  P16 P16_c01.jpg scan_box=485,976,909,1081 size=700x173
2026-12-03 08:52:49 UTC  CROP  P17 P17_c01.jpg scan_box=1302,955,1574,1047 size=700x237
2026-12-03 08:52:50 UTC  CROP  P18 P18_c01.jpg scan_box=432,1072,713,1239 size=700x416
2026-12-03 08:52:50 UTC  CROP  P19 P19_c01.jpg scan_box=286,1199,679,1342 size=700x255
2026-12-03 08:52:50 UTC  CROP  P19 P19_c02.jpg scan_box=744,1158,1571,1284 size=700x107
2026-12-03 08:52:50 UTC  CROP  P20 P20_c01.jpg scan_box=282,1326,640,1435 size=700x213
2026-12-03 08:52:50 UTC  CROP  P21 P21_c01.jpg scan_box=832,1304,1010,1400 size=700x378
2026-12-03 08:52:50 UTC  CROP  P22 P22_c01.jpg scan_box=1223,1251,1408,1377 size=700x477
2026-12-03 08:52:51 UTC  CROP  P23 P23_c01.jpg scan_box=233,1477,518,1573 size=700x236 on=G04
2026-12-03 08:52:51 UTC  CROP  P24 P24_c01.jpg scan_box=884,1450,1166,1546 size=700x238 on=G04
2026-12-03 08:52:51 UTC  CROP  P25 P25_c01.jpg scan_box=470,1552,963,1659 size=700x152 on=G04
2026-12-03 08:52:51 UTC  CROP  P26 P26_c01.jpg scan_box=691,1831,1038,2303 size=515x700 on=page.jpg
2026-12-03 08:52:51 UTC  CROP  P27 P27_c01.jpg scan_box=685,1837,895,2321 size=304x700 on=page.jpg
2026-12-03 08:52:51 UTC  CROP  P28 P28_c01.jpg scan_box=829,1855,1044,2279 size=355x700 on=page.jpg
2026-12-03 08:52:52 UTC  CROP  P29 P29_c01.jpg scan_box=2995,1296,3254,1424 size=700x346 on=G03
2026-12-03 08:52:52 UTC  CROP  P30 P30_c01.jpg scan_box=2686,1472,3163,1586 size=700x167 on=G04
2026-12-03 08:52:52 UTC  CROP  P31 P31_c01.jpg scan_box=2565,1811,3083,1922 size=700x150 on=G04
2026-12-03 08:52:52 UTC  CROP  P32 P32_c01.jpg scan_box=96,335,331,576 size=683x700 on=G01
2026-12-03 08:52:52 UTC  CROP  P34 P34_c01.jpg scan_box=2972,262,3270,435 size=700x406 on=G01
2026-12-03 08:52:52 UTC  CROP  P35 P35_c01.jpg scan_box=2955,452,3463,606 size=700x212 on=G01
2026-12-03 08:52:53 UTC  CROP  P36 P36_c01.jpg scan_box=83,2315,197,2446 size=609x700 on=page.jpg
2026-12-03 08:54:20 UTC  CROP  P29 P29_c02.jpg scan_box=2316,1358,2519,1471 size=700x390 on=G04
2026-12-03 08:54:21 UTC  CROP  P20 P20_c02.jpg scan_box=600,1319,832,1416 size=700x293
2026-12-03 08:54:21 UTC  CROP  P18 P18_c02.jpg scan_box=482,1154,722,1289 size=700x394
2026-12-03 08:55:44 UTC  READINGS  places=34 letters=62 seen_sha256=233e92d23621cc4f381372d17e1be079079aedc96b63584d5b637c0ea8c69a18
2026-12-03 08:57:07 UTC  CROP  P35 P35_c02.jpg scan_box=1946,1880,2316,2226 size=700x655 on=G05
2026-12-03 08:59:33 UTC  CROP-REFUSED  P34 used=40 cap=40
2026-12-03 09:01:16 UTC  APPLY  places=34 changed=19 page_sha256=65536ac44ce101a97cf2065c244cbf6737dc1de3565d03029876d04fc5a354fd answers_sha256=899fa49c46da2dab1a3e23bf943254d771dc292b4a61e14aba5c6c8694da10d0 unknown_commands=0
2026-12-03 09:01:16 UTC  DONE  all conditions hold
```
