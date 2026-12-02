# How the run worked: Q18_03_18_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_03_18_053

Page: cote 18, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 09:43:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:21:03 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=29
2026-12-02 09:22:56 UTC  CROP  P01 P01_c01.jpg scan_box=772,194,913,265 size=700x352
2026-12-02 09:22:57 UTC  CROP  P02 P02_c01.jpg scan_box=1388,189,1542,255 size=700x300
2026-12-02 09:22:57 UTC  CROP  P03 P03_c01.jpg scan_box=681,290,1342,354 size=700x68
2026-12-02 09:22:58 UTC  CROP  P04 P04_c01.jpg scan_box=252,404,544,497 size=700x223
2026-12-02 09:22:58 UTC  CROP  P04 P04_c02.jpg scan_box=955,411,1158,494 size=700x286
2026-12-02 09:22:59 UTC  CROP  P04 P04_c03.jpg scan_box=1148,413,1393,588 size=700x500
2026-12-02 09:22:59 UTC  CROP  P05 P05_c01.jpg scan_box=715,562,1142,632 size=700x115
2026-12-02 09:22:59 UTC  CROP  P06 P06_c01.jpg scan_box=238,699,696,771 size=700x110
2026-12-02 09:23:00 UTC  CROP  P07 P07_c01.jpg scan_box=823,643,1374,766 size=700x156
2026-12-02 09:23:00 UTC  CROP  P10 P10_c01.jpg scan_box=1373,731,1629,818 size=700x238
2026-12-02 09:23:01 UTC  CROP  P11 P11_c01.jpg scan_box=421,878,532,958 size=700x505
2026-12-02 09:23:01 UTC  CROP  P12 P12_c01.jpg scan_box=572,849,698,945 size=700x533
2026-12-02 09:23:01 UTC  CROP  P13 P13_c01.jpg scan_box=718,845,938,933 size=700x280
2026-12-02 09:23:02 UTC  CROP  P14 P14_c01.jpg scan_box=1189,827,1309,917 size=700x525
2026-12-02 09:23:02 UTC  CROP  P15 P15_c01.jpg scan_box=941,959,1247,1034 size=700x172
2026-12-02 09:23:02 UTC  CROP  P16 P16_c01.jpg scan_box=442,1047,866,1170 size=700x203
2026-12-02 09:23:03 UTC  CROP  P17 P17_c01.jpg scan_box=896,1090,1482,1188 size=700x117
2026-12-02 09:23:03 UTC  CROP  P18 P18_c01.jpg scan_box=305,1232,449,1291 size=700x287
2026-12-02 09:23:03 UTC  CROP  P21 P21_c01.jpg scan_box=1026,1364,1157,1447 size=700x444
2026-12-02 09:23:04 UTC  CROP  P22 P22_c01.jpg scan_box=1172,1383,1509,1444 size=700x127
2026-12-02 09:23:04 UTC  CROP  P23 P23_c01.jpg scan_box=310,1520,570,1578 size=700x156
2026-12-02 09:23:05 UTC  CROP  P24 P24_c01.jpg scan_box=551,1568,976,1679 size=700x183
2026-12-02 09:23:05 UTC  CROP  P24 P24_c02.jpg scan_box=1081,1554,1456,1649 size=700x177
2026-12-02 09:23:06 UTC  CROP  P25 P25_c01.jpg scan_box=469,1706,562,1777 size=700x534
2026-12-02 09:23:06 UTC  CROP  P26 P26_c01.jpg scan_box=314,1780,921,1879 size=700x114
2026-12-02 09:23:06 UTC  CROP  P28 P28_c01.jpg scan_box=315,1892,626,2020 size=700x288
2026-12-02 09:23:07 UTC  CROP  P29 P29_c01.jpg scan_box=680,1973,842,2045 size=700x311
2026-12-02 09:23:07 UTC  CROP  P29 P29_c02.jpg scan_box=927,1943,1200,2017 size=700x190
2026-12-02 09:23:08 UTC  CROP  P30 P30_c01.jpg scan_box=1330,1196,1641,1376 size=700x405 on=G04
2026-12-02 09:23:08 UTC  CROP  P31 P31_c01.jpg scan_box=1158,485,1352,594 size=700x393 on=G02
2026-12-02 09:25:10 UTC  READINGS  places=26 letters=50 seen_sha256=2311bf41e8f15130e83b9ee612dbd9dc73cac0a410540eaca09c9be2ea8d434a
2026-12-02 09:26:40 UTC  CROP  P04 P04_c04.jpg scan_box=1199,541,1291,581 size=700x304
2026-12-02 09:26:40 UTC  CROP  P14 P14_c02.jpg scan_box=999,834,1404,929 size=700x164
2026-12-02 09:26:41 UTC  CROP  P29 P29_c03.jpg scan_box=735,1977,813,2038 size=700x547
2026-12-02 09:30:45 UTC  APPLY  places=26 changed=10 page_sha256=3023b29c994fb3a75eb4290e7afe2b73a5789b533acbf74035cd711e0902bf54 answers_sha256=7b6e87e76eff5f81b31cdd89e3b50dab049113114e617fd440553ec27fd3ac28 unknown_commands=2
2026-12-02 09:30:45 UTC  DONE  all conditions hold
2026-12-02 09:41:26 UTC  APPLY  places=26 changed=10 page_sha256=c182043b8f78eeca8ca48c2ad73cb0380a05187187d46a5f07c4a98036878565 answers_sha256=227bc4199e0a24d78fa4f152879b5bbea0e5bfce9d0016508f41cad4ee41a807 unknown_commands=0
2026-12-02 09:41:26 UTC  DONE  all conditions hold
2026-12-02 09:43:45 UTC  DONE  all conditions hold
```
