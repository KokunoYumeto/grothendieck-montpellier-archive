# How the run worked: Q93_33_93_134

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_33_93_134

Page: cote 93, scan 134. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:32:24 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=24
2026-12-02 09:33:48 UTC  CROP  P01 P01_c01.jpg scan_box=383,273,620,346 size=700x216
2026-12-02 09:33:48 UTC  CROP  P02 P02_c01.jpg scan_box=664,278,746,341 size=700x538
2026-12-02 09:33:48 UTC  CROP  P03 P03_c01.jpg scan_box=889,273,977,334 size=700x485
2026-12-02 09:33:48 UTC  CROP  P05 P05_c01.jpg scan_box=845,469,985,542 size=700x365
2026-12-02 09:33:48 UTC  CROP  P07 P07_c01.jpg scan_box=443,611,793,809 size=700x396
2026-12-02 09:33:49 UTC  CROP  P07 P07_c02.jpg scan_box=1115,610,1246,705 size=700x508
2026-12-02 09:33:49 UTC  CROP  P07 P07_c03.jpg scan_box=1248,608,1429,707 size=700x383
2026-12-02 09:33:49 UTC  CROP  P09 P09_c01.jpg scan_box=1065,1369,1468,1472 size=700x179
2026-12-02 09:33:49 UTC  CROP  P10 P10_c01.jpg scan_box=391,1546,557,1643 size=700x409
2026-12-02 09:33:49 UTC  CROP  P11 P11_c01.jpg scan_box=816,1550,943,1639 size=700x491
2026-12-02 09:33:49 UTC  CROP  P14 P14_c01.jpg scan_box=538,1693,647,1806 size=675x700
2026-12-02 09:33:50 UTC  CROP  P14 P14_c02.jpg scan_box=707,1658,1039,1786 size=700x270
2026-12-02 09:33:50 UTC  CROP  P15 P15_c01.jpg scan_box=763,1778,921,1850 size=700x319
2026-12-02 09:33:50 UTC  CROP  P16 P16_c01.jpg scan_box=601,1856,684,1921 size=700x548
2026-12-02 09:33:50 UTC  CROP  P17 P17_c01.jpg scan_box=687,1855,776,1920 size=700x511
2026-12-02 09:33:50 UTC  CROP  P18 P18_c01.jpg scan_box=774,1837,887,1917 size=700x496
2026-12-02 09:33:50 UTC  CROP  P19 P19_c01.jpg scan_box=463,1988,769,2092 size=700x238
2026-12-02 09:33:50 UTC  CROP  P19 P19_c02.jpg scan_box=767,1973,1093,2075 size=700x219
2026-12-02 09:33:51 UTC  CROP  P20 P20_c01.jpg scan_box=463,2070,646,2168 size=700x375
2026-12-02 09:33:51 UTC  CROP  P21 P21_c01.jpg scan_box=678,2071,889,2147 size=700x252
2026-12-02 09:35:25 UTC  CROP  P19 P19_c03.jpg scan_box=918,1917,1032,1988 size=700x436
2026-12-02 09:36:17 UTC  READINGS  places=17 letters=34 seen_sha256=e220d94f92bb6dccccb89a297ee30212efcc4e55ca5099dd10551d8f3cf92107
2026-12-02 09:38:57 UTC  CROP  X01 X01_c01.jpg scan_box=625,1423,925,1511 size=700x205 on=G04
2026-12-02 09:38:57 UTC  CROP  X02 X02_c01.jpg scan_box=266,1614,507,1721 size=700x311 on=G04
2026-12-02 09:38:57 UTC  CROP  X03 X03_c01.jpg scan_box=628,2133,955,2205 size=700x154 on=G05
2026-12-02 09:38:57 UTC  CROP  X04 X04_c01.jpg scan_box=1167,2104,1514,2222 size=700x238 on=page.jpg
2026-12-02 09:40:55 UTC  APPLY  places=17 changed=13 page_sha256=d39ec4c1e2d1709edca15d7fd592e47ea3d38b61ac1869f0035c8147b8f686f6 answers_sha256=05018e9a10859a32451fac6ffc6282edd5d83f8ff5a845c0140010f49339b80c unknown_commands=0
2026-12-02 09:40:55 UTC  DONE  all conditions hold
2026-12-02 09:48:26 UTC  DONE  all conditions hold
```
