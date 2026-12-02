# How the run worked: Q43_02_43_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q43_02_43_065

Page: cote 43, scan 65. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 19 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| PLAIN | 4 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 23 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 24 |
| kept, on a close-up | 4 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:22:58 UTC  PLACES  places=32 pictures=6 his=0 placed_by_map=25
2026-12-02 09:24:25 UTC  CROP  P01 P01_c01.jpg scan_box=167,45,537,168 size=700x233 on=page.jpg
2026-12-02 09:24:25 UTC  CROP  P02 P02_c01.jpg scan_box=223,243,380,346 size=700x459
2026-12-02 09:24:25 UTC  CROP  P02 P02_c02.jpg scan_box=469,203,629,328 size=700x547
2026-12-02 09:24:25 UTC  CROP  P03 P03_c01.jpg scan_box=522,336,849,438 size=700x218
2026-12-02 09:24:26 UTC  CROP  P03 P03_c02.jpg scan_box=556,522,708,608 size=700x396
2026-12-02 09:24:26 UTC  CROP  P04 P04_c01.jpg scan_box=274,612,626,687 size=700x149
2026-12-02 09:24:26 UTC  CROP  P05 P05_c01.jpg scan_box=274,692,630,797 size=700x206
2026-12-02 09:24:27 UTC  CROP  P05 P05_c02.jpg scan_box=617,757,1094,906 size=700x219
2026-12-02 09:24:27 UTC  CROP  P06 P06_c01.jpg scan_box=702,995,773,1081 size=578x700 on=G03
2026-12-02 09:24:27 UTC  CROP  P08 P08_c01.jpg scan_box=797,998,862,1082 size=542x700 on=G03
2026-12-02 09:24:27 UTC  CROP  P12 P12_c01.jpg scan_box=964,961,1041,1076 size=469x700 on=G03
2026-12-02 09:24:27 UTC  CROP  P13 P13_c01.jpg scan_box=572,1110,883,1211 size=700x227
2026-12-02 09:24:28 UTC  CROP  P14 P14_c01.jpg scan_box=957,1108,1661,1210 size=700x101
2026-12-02 09:24:28 UTC  CROP  P15 P15_c01.jpg scan_box=572,1240,797,1365 size=700x389
2026-12-02 09:24:28 UTC  CROP  P16 P16_c01.jpg scan_box=1438,1244,1655,1344 size=700x323
2026-12-02 09:24:28 UTC  CROP  P17 P17_c01.jpg scan_box=1347,1313,1511,1372 size=700x252
2026-12-02 09:24:28 UTC  CROP  P18 P18_c01.jpg scan_box=1471,1326,1604,1384 size=700x305
2026-12-02 09:24:29 UTC  CROP  P19 P19_c01.jpg scan_box=1252,1378,1430,1449 size=700x279
2026-12-02 09:24:29 UTC  CROP  P20 P20_c01.jpg scan_box=88,1420,590,1599 size=700x250
2026-12-02 09:24:29 UTC  CROP  P20 P20_c02.jpg scan_box=378,1562,592,1695 size=700x435
2026-12-02 09:24:29 UTC  CROP  P21 P21_c01.jpg scan_box=896,1444,1204,1515 size=700x161
2026-12-02 09:24:29 UTC  CROP  P22 P22_c01.jpg scan_box=1319,1448,1599,1508 size=700x150
2026-12-02 09:24:29 UTC  CROP  P23 P23_c01.jpg scan_box=874,1501,1360,1572 size=700x102
2026-12-02 09:24:29 UTC  CROP  P24 P24_c01.jpg scan_box=1440,1501,1611,1566 size=700x266
2026-12-02 09:24:30 UTC  CROP  P25 P25_c01.jpg scan_box=1062,1571,1208,1634 size=700x302
2026-12-02 09:24:30 UTC  CROP  P26 P26_c01.jpg scan_box=160,1667,675,1755 size=700x120
2026-12-02 09:24:30 UTC  CROP  P27 P27_c01.jpg scan_box=382,1734,539,1794 size=700x268
2026-12-02 09:24:30 UTC  CROP  P28 P28_c01.jpg scan_box=679,1699,858,1783 size=700x328
2026-12-02 09:24:30 UTC  CROP  P29 P29_c01.jpg scan_box=581,1791,700,1843 size=700x306
2026-12-02 09:24:30 UTC  CROP  P31 P31_c01.jpg scan_box=312,1945,777,1998 size=700x80
2026-12-02 09:24:31 UTC  CROP  P32 P32_c01.jpg scan_box=464,2001,626,2062 size=700x264
2026-12-02 09:25:50 UTC  CROP  P34 P34_c01.jpg scan_box=99,1271,561,1418 size=700x223 on=G04
2026-12-02 09:25:51 UTC  CROP  P05 P05_c03.jpg scan_box=710,815,807,898 size=700x599
2026-12-02 09:25:51 UTC  CROP  P05 P05_c04.jpg scan_box=935,756,1094,830 size=700x326
2026-12-02 09:26:46 UTC  READINGS  places=32 letters=54 seen_sha256=f1b020c590e1499c963df3cd0e102fb4e79b8e5121171e3c24878915df897e35
2026-12-02 09:29:09 UTC  CROP  P20 P20_c03.jpg scan_box=591,1414,800,1519 size=700x352
2026-12-02 09:29:09 UTC  CROP  P26 P26_c02.jpg scan_box=275,1675,430,1740 size=700x294
2026-12-02 09:30:41 UTC  CROP  P03 P03_c03.jpg scan_box=767,364,844,419 size=700x500
2026-12-02 09:30:41 UTC  CROP  P14 P14_c02.jpg scan_box=1577,1113,1659,1167 size=700x461
2026-12-02 09:32:28 UTC  APPLY  places=32 changed=24 page_sha256=31aa479a2db3c4dadf382d24897ad143933f81c9d37d8196c6ac26b4a8a1c0b5 answers_sha256=56836ce17236d842121cfe4b10bc318309bea79c32148bb3288723602c35e24a unknown_commands=0
2026-12-02 09:32:28 UTC  DONE  all conditions hold
2026-12-02 09:47:40 UTC  DONE  all conditions hold
```
