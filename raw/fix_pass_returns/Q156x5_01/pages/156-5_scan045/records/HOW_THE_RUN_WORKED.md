# How the run worked: Q156x5_01_156-5_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5_01_156-5_045

Page: cote 156-5, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 12:28:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 7 |
| PLAIN | 1 |
| SKELETON | 7 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 24 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 17 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:43:13 UTC  PLACES  places=32 pictures=5 his=0 placed_by_map=34
2026-12-03 11:44:56 UTC  CROP  P01 P01_c01.jpg scan_box=563,174,658,245 size=700x523
2026-12-03 11:44:56 UTC  CROP  P02 P02_c01.jpg scan_box=898,171,984,243 size=700x586
2026-12-03 11:44:56 UTC  CROP  P03 P03_c01.jpg scan_box=337,264,685,346 size=700x165
2026-12-03 11:44:56 UTC  CROP  P04 P04_c01.jpg scan_box=334,331,992,442 size=700x118
2026-12-03 11:44:56 UTC  CROP  P05 P05_c01.jpg scan_box=877,482,1205,552 size=700x149
2026-12-03 11:44:56 UTC  CROP  P06 P06_c01.jpg scan_box=1115,627,1193,717 size=607x700
2026-12-03 11:44:57 UTC  CROP  P07 P07_c01.jpg scan_box=349,821,433,858 size=700x308
2026-12-03 11:44:57 UTC  CROP  P08 P08_c01.jpg scan_box=486,770,561,853 size=633x700
2026-12-03 11:44:57 UTC  CROP  P09 P09_c01.jpg scan_box=1293,722,1403,813 size=700x579
2026-12-03 11:44:57 UTC  CROP  P10 P10_c01.jpg scan_box=500,858,584,942 size=700x700
2026-12-03 11:44:57 UTC  CROP  P11 P11_c01.jpg scan_box=826,871,946,919 size=700x280
2026-12-03 11:44:57 UTC  CROP  P12 P12_c01.jpg scan_box=324,934,1083,1042 size=700x100
2026-12-03 11:44:58 UTC  CROP  P14 P14_c01.jpg scan_box=1563,1072,1655,1168 size=671x700 on=G03
2026-12-03 11:44:58 UTC  CROP  P15 P15_c01.jpg scan_box=1106,1180,1365,1274 size=700x254
2026-12-03 11:44:58 UTC  CROP  P16 P16_c01.jpg scan_box=760,1267,1005,1371 size=700x297
2026-12-03 11:44:58 UTC  CROP  P17 P17_c01.jpg scan_box=476,1395,638,1492 size=700x419
2026-12-03 11:44:58 UTC  CROP  P18 P18_c01.jpg scan_box=704,1402,1018,1483 size=700x181
2026-12-03 11:44:58 UTC  CROP  P19 P19_c01.jpg scan_box=301,1523,673,1624 size=700x190
2026-12-03 11:44:59 UTC  CROP  P20 P20_c01.jpg scan_box=1348,1741,1657,1820 size=700x179
2026-12-03 11:44:59 UTC  CROP  P21 P21_c01.jpg scan_box=897,1805,1664,1901 size=700x88
2026-12-03 11:44:59 UTC  CROP  P22 P22_c01.jpg scan_box=1246,1881,1662,1957 size=700x128
2026-12-03 11:44:59 UTC  CROP  P24 P24_c01.jpg scan_box=595,2107,699,2179 size=700x485
2026-12-03 11:44:59 UTC  CROP  P27 P27_c01.jpg scan_box=985,2155,1108,2250 size=700x541
2026-12-03 11:44:59 UTC  CROP  P28 P28_c01.jpg scan_box=1263,2181,1453,2254 size=700x269
2026-12-03 11:45:00 UTC  CROP  P29 P29_c01.jpg scan_box=732,2231,845,2307 size=700x471
2026-12-03 11:45:00 UTC  CROP  P31 P31_c01.jpg scan_box=1352,2240,1438,2307 size=700x545
2026-12-03 11:45:00 UTC  CROP  P32 P32_c01.jpg scan_box=273,2301,432,2344 size=700x189
2026-12-03 11:45:00 UTC  CROP  P33 P33_c01.jpg scan_box=719,2289,819,2342 size=700x371
2026-12-03 11:45:00 UTC  CROP  P34 P34_c01.jpg scan_box=1487,2301,1582,2340 size=700x287
2026-12-03 11:45:00 UTC  CROP  P35 P35_c01.jpg scan_box=15,609,591,1256 size=623x700 on=page.jpg
2026-12-03 11:45:01 UTC  CROP  P35 P35_c02.jpg scan_box=0,996,455,1559 size=566x700 on=page.jpg
2026-12-03 11:45:24 UTC  CROP  P21 P21_c02.jpg scan_box=1187,1784,1664,1864 size=700x117
2026-12-03 11:45:24 UTC  CROP  P32 P32_c02.jpg scan_box=398,2303,595,2347 size=700x156
2026-12-03 11:46:52 UTC  READINGS  places=32 letters=63 seen_sha256=325d01924c00d06ffe66758d8edae0a62b4a1a624de3c36102603a15d992e182
2026-12-03 11:47:47 UTC  CROP  P22 P22_c02.jpg scan_box=937,1938,1569,2042 size=700x115
2026-12-03 11:49:58 UTC  APPLY  places=32 changed=13 page_sha256=bfe169a02087dec7e34e738c541c6d4634714612e8493fe9da0db7888e420888 answers_sha256=66c09ea74548c56ec1291db1031d252090a283731aff76ff9ddac907898d968d unknown_commands=0
2026-12-03 11:49:58 UTC  DONE  all conditions hold
2026-12-03 12:28:13 UTC  DONE  all conditions hold
```
