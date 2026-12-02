# How the run worked: Q101_08_101_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_08_101_043

Page: cote 101, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 09:28:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 11 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:37:40 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=33
2026-12-02 08:41:42 UTC  CROP  P02 P02_c01.jpg scan_box=185,105,703,211 size=700x143
2026-12-02 08:41:42 UTC  CROP  P03 P03_c01.jpg scan_box=265,186,680,276 size=700x152
2026-12-02 08:41:42 UTC  CROP  P05 P05_c01.jpg scan_box=350,343,551,436 size=700x324
2026-12-02 08:41:43 UTC  CROP  P05 P05_c02.jpg scan_box=662,342,779,437 size=700x568
2026-12-02 08:41:43 UTC  CROP  P06 P06_c01.jpg scan_box=1134,364,1635,451 size=700x122
2026-12-02 08:41:43 UTC  CROP  P07 P07_c01.jpg scan_box=595,434,965,529 size=700x180
2026-12-02 08:41:43 UTC  CROP  P08 P08_c01.jpg scan_box=423,526,934,566 size=700x55
2026-12-02 08:41:43 UTC  CROP  P09 P09_c01.jpg scan_box=181,554,646,611 size=700x86
2026-12-02 08:41:43 UTC  CROP  P14 P14_c01.jpg scan_box=324,681,589,776 size=700x251
2026-12-02 08:41:44 UTC  CROP  P15 P15_c01.jpg scan_box=844,647,1252,740 size=700x160
2026-12-02 08:41:44 UTC  CROP  P16 P16_c01.jpg scan_box=708,706,1297,901 size=700x232
2026-12-02 08:41:44 UTC  CROP  P16 P16_c02.jpg scan_box=1228,703,1673,900 size=700x310
2026-12-02 08:41:44 UTC  CROP  P17 P17_c01.jpg scan_box=626,821,822,914 size=700x332
2026-12-02 08:41:44 UTC  CROP  P18 P18_c01.jpg scan_box=575,915,1175,1020 size=700x123
2026-12-02 08:41:44 UTC  CROP  P18 P18_c02.jpg scan_box=1159,916,1596,1044 size=700x205
2026-12-02 08:41:45 UTC  CROP  P19 P19_c01.jpg scan_box=1131,1048,1265,1147 size=700x517
2026-12-02 08:41:45 UTC  CROP  P20 P20_c01.jpg scan_box=386,1152,593,1236 size=700x284
2026-12-02 08:41:45 UTC  CROP  P22 P22_c01.jpg scan_box=638,1221,967,1312 size=700x194
2026-12-02 08:41:45 UTC  CROP  P23 P23_c01.jpg scan_box=1137,1213,1599,1327 size=700x173
2026-12-02 08:41:45 UTC  CROP  P24 P24_c01.jpg scan_box=246,1330,517,1452 size=700x315
2026-12-02 08:41:45 UTC  CROP  P25 P25_c01.jpg scan_box=707,1372,896,1454 size=700x304
2026-12-02 08:41:46 UTC  CROP  P26 P26_c01.jpg scan_box=477,1429,1064,1541 size=700x134
2026-12-02 08:41:46 UTC  CROP  P26 P26_c02.jpg scan_box=1056,1434,1256,1545 size=700x388
2026-12-02 08:41:46 UTC  CROP  P27 P27_c01.jpg scan_box=289,1541,722,1634 size=700x150
2026-12-02 08:41:46 UTC  CROP  P28 P28_c01.jpg scan_box=311,1634,500,1737 size=700x381
2026-12-02 08:41:46 UTC  CROP  P28 P28_c02.jpg scan_box=1047,1555,1311,1797 size=700x642
2026-12-02 08:41:46 UTC  CROP  P29 P29_c01.jpg scan_box=1402,1633,1612,1783 size=700x500
2026-12-02 08:41:47 UTC  CROP  P32 P32_c01.jpg scan_box=59,1891,274,1997 size=700x345
2026-12-02 08:41:47 UTC  CROP  P33 P33_c01.jpg scan_box=605,1968,756,2056 size=700x408
2026-12-02 08:41:47 UTC  CROP  P33 P33_c02.jpg scan_box=1195,1971,1522,2096 size=700x268
2026-12-02 08:41:47 UTC  CROP  P34 P34_c01.jpg scan_box=931,210,1303,289 size=700x149 on=G01
2026-12-02 08:44:55 UTC  READINGS  places=27 letters=53 seen_sha256=cdfb44aea995932f160d82b0b1ebe2e2900323603e42364196d63789b917df7a
2026-12-02 08:47:48 UTC  CROP  X01 X01_c01.jpg scan_box=312,595,416,659 size=700x431 on=G02
2026-12-02 09:14:46 UTC  APPLY  places=27 changed=14 page_sha256=287a2643f4eb17d7fc4ef90f7370c14badfdbdfac33640015b6211735f45ff58 answers_sha256=c5d04a079a6f22c1019e51cefc4cecdf60ee642b943a90788f8412c34dbb2198 unknown_commands=2
2026-12-02 09:14:46 UTC  DONE-NOT-YET  2 missing
2026-12-02 09:26:32 UTC  CROP  X02 X02_c01.jpg scan_box=68,767,435,836 size=700x132 on=page
2026-12-02 09:26:33 UTC  CROP  X03 X03_c01.jpg scan_box=72,901,485,970 size=700x117 on=page
2026-12-02 09:27:33 UTC  APPLY  places=27 changed=14 page_sha256=287a2643f4eb17d7fc4ef90f7370c14badfdbdfac33640015b6211735f45ff58 answers_sha256=db9a34f03278336dd5dbd55b2f78791dffc38d876a0800b65875089639410017 unknown_commands=2
2026-12-02 09:27:33 UTC  DONE  all conditions hold
2026-12-02 09:28:33 UTC  DONE  all conditions hold
```
