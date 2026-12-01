# How the run worked: N34_06_34_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_06_34_075

Page: cote 34, scan 75. Written by tools/done.py from out/progress.log, 2026-12-01 18:11:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:50:08 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=19
2026-12-01 17:51:19 UTC  CROP  P03 P03_c01.jpg scan_box=788,252,853,319 size=679x700
2026-12-01 17:51:20 UTC  CROP  P08 P08_c01.jpg scan_box=554,494,792,580 size=700x253
2026-12-01 17:51:21 UTC  CROP  P10 P10_c01.jpg scan_box=1373,493,1652,568 size=700x188
2026-12-01 17:51:22 UTC  CROP  P12 P12_c01.jpg scan_box=274,816,463,891 size=700x278
2026-12-01 17:51:23 UTC  CROP  P13 P13_c01.jpg scan_box=976,795,1195,876 size=700x259
2026-12-01 17:51:23 UTC  CROP  P14 P14_c01.jpg scan_box=468,1040,828,1143 size=700x200
2026-12-01 17:51:24 UTC  CROP  P14 P14_c02.jpg scan_box=834,1044,1430,1157 size=700x133
2026-12-01 17:51:24 UTC  CROP  P21 P21_c01.jpg scan_box=1061,1381,1610,1442 size=700x78
2026-12-01 17:51:25 UTC  CROP  P23 P23_c01.jpg scan_box=1050,1415,1590,1514 size=700x128
2026-12-01 17:51:25 UTC  CROP  P27 P27_c01.jpg scan_box=577,1694,775,1774 size=700x283
2026-12-01 17:51:25 UTC  CROP  P28 P28_c01.jpg scan_box=1033,1665,1278,1758 size=700x266
2026-12-01 17:51:26 UTC  CROP  P31 P31_c01.jpg scan_box=632,1844,1006,1928 size=700x157
2026-12-01 17:51:26 UTC  CROP  P34 P34_c01.jpg scan_box=322,2009,509,2081 size=700x270
2026-12-01 17:51:26 UTC  CROP  P38 P38_c01.jpg scan_box=210,1701,564,1870 size=700x334
2026-12-01 17:52:16 UTC  CROP  P12 P12_c02.jpg scan_box=342,813,404,872 size=700x666
2026-12-01 17:52:17 UTC  CROP  P14 P14_c03.jpg scan_box=1184,1052,1255,1155 size=483x700
2026-12-01 17:52:17 UTC  CROP  P23 P23_c02.jpg scan_box=1237,1407,1356,1468 size=700x359
2026-12-01 17:53:15 UTC  READINGS  places=14 letters=27 seen_sha256=eb727f3c5ebd6a3fac1705331ebf9a180351200adb1d2267cc38fc5bc8867dea
2026-12-01 17:54:36 UTC  CROP  P31 P31_c02.jpg scan_box=1039,1852,1288,1931 size=700x222
2026-12-01 17:55:45 UTC  APPLY  places=14 changed=7 page_sha256=1010513b03a0a0c99106f42bb46400e4d8034be1be6caa92e0b1a47c25a75f4f answers_sha256=08e4670575b5856f0ca31499cd1250b5d1e24bfe9f2a87168959155c1716bddf unknown_commands=0
2026-12-01 17:55:45 UTC  DONE  all conditions hold
2026-12-01 18:10:46 UTC  APPLY  places=14 changed=7 page_sha256=1010513b03a0a0c99106f42bb46400e4d8034be1be6caa92e0b1a47c25a75f4f answers_sha256=8311fddb022a98186c2b02671223ce91a18c87a4efc013edc4316405d4bccd6f unknown_commands=0
2026-12-01 18:10:46 UTC  DONE  all conditions hold
2026-12-01 18:11:17 UTC  DONE  all conditions hold
```
