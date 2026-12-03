# How the run worked: Q137_13_137_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_13_137_062

Page: cote 137, scan 62. Written by tools/done.py from out/progress.log, 2026-12-03 09:13:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 12 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| SENSE | 5 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 22 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 27 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:05:04 UTC  PLACES  places=29 pictures=7 his=0 placed_by_map=34
2026-12-03 09:05:51 UTC  CROP  P01 P01_c01.jpg scan_box=831,57,1123,145 size=700x211
2026-12-03 09:05:51 UTC  CROP  P02 P02_c01.jpg scan_box=557,137,706,211 size=700x348
2026-12-03 09:05:52 UTC  CROP  P03 P03_c01.jpg scan_box=718,132,901,211 size=700x302
2026-12-03 09:05:52 UTC  CROP  P04 P04_c01.jpg scan_box=1222,143,1312,218 size=700x583
2026-12-03 09:05:52 UTC  CROP  P05 P05_c01.jpg scan_box=714,224,925,292 size=700x226
2026-12-03 09:05:53 UTC  CROP  P06 P06_c01.jpg scan_box=941,220,1140,285 size=700x229
2026-12-03 09:05:53 UTC  CROP  P07 P07_c01.jpg scan_box=285,360,1150,418 size=700x47
2026-12-03 09:05:53 UTC  CROP  P08 P08_c01.jpg scan_box=290,411,543,467 size=700x155
2026-12-03 09:05:54 UTC  CROP  P09 P09_c01.jpg scan_box=440,451,638,511 size=700x212
2026-12-03 09:05:54 UTC  CROP  P10 P10_c01.jpg scan_box=931,449,1118,510 size=700x228
2026-12-03 09:05:55 UTC  CROP  P11 P11_c01.jpg scan_box=470,523,555,578 size=700x453
2026-12-03 09:05:55 UTC  CROP  P12 P12_c01.jpg scan_box=790,519,905,573 size=700x329
2026-12-03 09:05:55 UTC  CROP  P13 P13_c01.jpg scan_box=542,568,820,637 size=700x174
2026-12-03 09:05:56 UTC  CROP  P14 P14_c01.jpg scan_box=308,647,504,720 size=700x261
2026-12-03 09:05:56 UTC  CROP  P15 P15_c01.jpg scan_box=546,650,851,704 size=700x124
2026-12-03 09:05:56 UTC  CROP  P16 P16_c01.jpg scan_box=631,718,938,782 size=700x146
2026-12-03 09:05:57 UTC  CROP  P17 P17_c01.jpg scan_box=315,782,804,882 size=700x143 on=G03
2026-12-03 09:05:57 UTC  CROP  P18 P18_c01.jpg scan_box=1045,783,1372,849 size=700x141 on=G03
2026-12-03 09:05:58 UTC  CROP  P19 P19_c01.jpg scan_box=298,970,887,1045 size=700x89
2026-12-03 09:06:41 UTC  CROP  P20 P20_c01.jpg scan_box=923,936,1456,1015 size=700x104 on=G05
2026-12-03 09:06:42 UTC  CROP  P22 P22_c01.jpg scan_box=728,1263,945,1320 size=700x184 on=G05
2026-12-03 09:06:42 UTC  CROP  P23 P23_c01.jpg scan_box=320,1343,801,1418 size=700x109 on=G06
2026-12-03 09:06:42 UTC  CROP  P24 P24_c01.jpg scan_box=889,1550,999,1619 size=700x439 on=G06
2026-12-03 09:06:43 UTC  CROP  P26 P26_c01.jpg scan_box=721,1697,895,1768 size=700x286 on=G07
2026-12-03 09:06:43 UTC  CROP  P27 P27_c01.jpg scan_box=1018,1766,1177,1837 size=700x313 on=G07
2026-12-03 09:06:44 UTC  CROP  P29 P29_c01.jpg scan_box=783,1836,957,1909 size=700x294 on=G07
2026-12-03 09:06:44 UTC  CROP  P30 P30_c01.jpg scan_box=340,1859,958,1982 size=700x139 on=page.jpg
2026-12-03 09:06:44 UTC  CROP  P30 P30_c02.jpg scan_box=969,1871,1476,2004 size=700x184 on=page.jpg
2026-12-03 09:06:45 UTC  CROP  P33 P33_c01.jpg scan_box=980,1963,1391,2056 size=700x158 on=page.jpg
2026-12-03 09:06:45 UTC  CROP  P34 P34_c01.jpg scan_box=355,2037,1077,2134 size=700x94 on=page.jpg
2026-12-03 09:07:44 UTC  CROP  P29 P29_c02.jpg scan_box=884,1830,1202,1915 size=700x187 on=page.jpg
2026-12-03 09:07:44 UTC  CROP  P33 P33_c02.jpg scan_box=336,2037,581,2123 size=700x246 on=page.jpg
2026-12-03 09:08:34 UTC  READINGS  places=29 letters=56 seen_sha256=0e85ca0e59e27e70016df9a6300d8d3f5d89aab05004597abe6f1d7bbd676681
2026-12-03 09:10:40 UTC  CROP  P30 P30_c03.jpg scan_box=307,1982,947,2049 size=700x73 on=page.jpg
2026-12-03 09:10:40 UTC  CROP  X01 X01_c01.jpg scan_box=637,1261,718,1318 size=700x493 on=G05
2026-12-03 09:10:40 UTC  CROP  X02 X02_c01.jpg scan_box=1021,1696,1118,1761 size=700x469 on=G07
2026-12-03 09:13:18 UTC  APPLY  places=29 changed=27 page_sha256=94b0628e4aa2af850014190c495c33909d7b61b697cb273d61f42a839d3c1bb5 answers_sha256=3675c4f58d90cb29ad8b4f481dfb51dc4b21c7fb6669c944251b1e6b9965682d unknown_commands=0
2026-12-03 09:13:18 UTC  DONE  all conditions hold
```
