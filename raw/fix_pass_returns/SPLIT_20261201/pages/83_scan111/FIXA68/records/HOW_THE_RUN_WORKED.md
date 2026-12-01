# How the run worked: FIXA68_83_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA68_83_111

Page: cote 83, scan 111. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:07:03 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=0
2026-12-01 11:08:14 UTC  CROP  P01 P01_c01.jpg scan_box=328,64,419,168 size=612x700
2026-12-01 11:08:14 UTC  CROP  P04 P04_c01.jpg scan_box=1212,184,1311,273 size=700x629
2026-12-01 11:08:14 UTC  CROP  P05 P05_c01.jpg scan_box=672,295,792,378 size=700x484
2026-12-01 11:08:14 UTC  CROP  P05 P05_c02.jpg scan_box=866,293,1115,378 size=700x239
2026-12-01 11:08:14 UTC  CROP  P06 P06_c01.jpg scan_box=747,614,991,701 size=700x250
2026-12-01 11:08:14 UTC  CROP  P07 P07_c01.jpg scan_box=767,728,1002,824 size=700x286 on=G03
2026-12-01 11:08:14 UTC  CROP  P08 P08_c01.jpg scan_box=1388,822,1530,899 size=700x380
2026-12-01 11:08:14 UTC  CROP  P10 P10_c01.jpg scan_box=459,1100,1021,1203 size=700x128
2026-12-01 11:08:14 UTC  CROP  P12 P12_c01.jpg scan_box=1212,1031,1502,1149 size=700x285
2026-12-01 11:08:14 UTC  CROP  P13 P13_c01.jpg scan_box=1416,1109,1636,1218 size=700x347
2026-12-01 11:08:14 UTC  CROP  P15 P15_c01.jpg scan_box=1038,1574,1201,1667 size=700x399
2026-12-01 11:08:14 UTC  CROP  P16 P16_c01.jpg scan_box=405,1722,537,1810 size=700x467
2026-12-01 11:08:14 UTC  CROP  P18 P18_c01.jpg scan_box=873,1695,1290,1797 size=700x171
2026-12-01 11:08:14 UTC  CROP  P23 P23_c01.jpg scan_box=1007,1908,1298,2006 size=700x236
2026-12-01 11:08:14 UTC  CROP  P26 P26_c01.jpg scan_box=19,1937,458,2348 size=700x655 on=page.jpg
2026-12-01 11:08:14 UTC  CROP  P26 P26_c02.jpg scan_box=362,1773,650,2085 size=646x700 on=page.jpg
2026-12-01 11:09:02 UTC  CROP  P17 P17_c01.jpg scan_box=689,1726,816,1810 size=700x463
2026-12-01 11:09:03 UTC  CROP  P20 P20_c01.jpg scan_box=811,1786,1292,1910 size=700x180
2026-12-01 11:09:03 UTC  CROP  P21 P21_c01.jpg scan_box=253,1934,704,2048 size=700x177
2026-12-01 11:09:03 UTC  CROP  P24 P24_c01.jpg scan_box=261,2049,771,2174 size=700x172
2026-12-01 11:09:03 UTC  CROP  P25 P25_c01.jpg scan_box=968,2146,1106,2214 size=700x345
2026-12-01 11:09:03 UTC  CROP  P26 P26_c03.jpg scan_box=19,1773,666,2352 size=700x626 on=page.jpg
2026-12-01 15:06:00 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=19
2026-12-01 15:07:17 UTC  CROP  P02 P02_c01.jpg scan_box=615,38,822,177 size=700x470
2026-12-01 15:07:17 UTC  CROP  P03 P03_c01.jpg scan_box=818,201,995,266 size=700x257
2026-12-01 15:07:17 UTC  CROP  P12 P12_c02.jpg scan_box=1385,1028,1497,1094 size=700x412
2026-12-01 15:07:59 UTC  READINGS  places=20 letters=36 seen_sha256=8a3444ab56ae4a9270ea836dab993b6ada534ea2224b1e4c263bec6427c6383f
2026-12-01 15:08:14 UTC  CROP  P07 P07_c02.jpg scan_box=1090,743,1212,820 size=700x442
2026-12-01 15:08:14 UTC  CROP  P16 P16_c02.jpg scan_box=658,958,843,1045 size=700x329 on=G02
2026-12-01 15:08:14 UTC  CROP  P16 P16_c03.jpg scan_box=404,1721,575,1822 size=700x413 on=G04
2026-12-01 15:08:14 UTC  CROP  P18 P18_c02.jpg scan_box=855,1702,1312,1805 size=700x158 on=G04
2026-12-01 15:09:16 UTC  APPLY  places=20 changed=10 page_sha256=f22569965c1565429a744d4c030605bab2e733fbd823e58980ffc8d4a9297645 answers_sha256=665031c1be4bfde249db9030db39b512275591053b5d2b135401dfa75a3b6f04 unknown_commands=0
2026-12-01 15:09:39 UTC  APPLY  places=20 changed=10 page_sha256=49b6822a0c13b36d5ead9dce3906b9acd2b74041edf293d1d80961a77a5e45b8 answers_sha256=c8a8ca5dbd1173546218ddf29ff29ebdb3d7047fbba006cd9eb764cc96403e91 unknown_commands=0
2026-12-01 15:09:41 UTC  DONE  all conditions hold
2026-12-01 15:39:38 UTC  DONE  all conditions hold
```
