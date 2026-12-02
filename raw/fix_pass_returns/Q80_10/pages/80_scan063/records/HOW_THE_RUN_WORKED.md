# How the run worked: Q80_10_80_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_10_80_063

Page: cote 80, scan 63. Written by tools/done.py from out/progress.log, 2026-12-02 13:38:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:17:37 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=37
2026-12-02 13:19:47 UTC  CROP  P03 P03_c01.jpg scan_box=512,140,762,212 size=700x202 on=G01
2026-12-02 13:19:47 UTC  CROP  P04 P04_c01.jpg scan_box=1006,118,1132,203 size=700x472 on=G01
2026-12-02 13:19:47 UTC  CROP  P05 P05_c01.jpg scan_box=1230,116,1389,198 size=700x361 on=G01
2026-12-02 13:19:47 UTC  CROP  P06 P06_c01.jpg scan_box=1285,231,1354,293 size=700x629 on=G01
2026-12-02 13:19:47 UTC  CROP  P08 P08_c01.jpg scan_box=916,279,1370,356 size=700x119 on=G01
2026-12-02 13:19:47 UTC  CROP  P08 P08_c02.jpg scan_box=1366,269,1638,358 size=700x229 on=G01
2026-12-02 13:19:47 UTC  CROP  P09 P09_c01.jpg scan_box=994,431,1197,508 size=700x266 on=G01
2026-12-02 13:19:48 UTC  CROP  P15 P15_c01.jpg scan_box=626,793,712,851 size=700x472 on=G02
2026-12-02 13:19:48 UTC  CROP  P16 P16_c01.jpg scan_box=900,760,987,836 size=700x611 on=G02
2026-12-02 13:19:48 UTC  CROP  P17 P17_c01.jpg scan_box=1225,695,1424,801 size=700x373 on=G02
2026-12-02 13:19:48 UTC  CROP  P19 P19_c01.jpg scan_box=652,1016,741,1081 size=700x511 on=G02
2026-12-02 13:19:48 UTC  CROP  P21 P21_c01.jpg scan_box=390,1219,455,1299 size=569x700 on=G03
2026-12-02 13:19:49 UTC  CROP  P23 P23_c01.jpg scan_box=563,1360,869,1456 size=700x220 on=G03
2026-12-02 13:19:49 UTC  CROP  P24 P24_c01.jpg scan_box=625,1488,767,1579 size=700x449 on=G03
2026-12-02 13:19:49 UTC  CROP  P27 P27_c01.jpg scan_box=527,1611,984,1736 size=700x191 on=G03
2026-12-02 13:19:49 UTC  CROP  P28 P28_c01.jpg scan_box=860,1663,1032,1748 size=700x346 on=G03
2026-12-02 13:19:49 UTC  CROP  P30 P30_c01.jpg scan_box=350,2019,743,2115 size=700x171 on=G04
2026-12-02 13:19:50 UTC  CROP  P38 P38_c01.jpg scan_box=1379,2231,1624,2313 size=700x234 on=G04
2026-12-02 13:19:50 UTC  CROP  P39 P39_c01.jpg scan_box=22,1686,418,1947 size=700x461 on=G03
2026-12-02 13:22:55 UTC  CROP  P08 P08_c03.jpg scan_box=1287,280,1352,337 size=700x614 on=G01
2026-12-02 13:22:55 UTC  CROP  P39 P39_c02.jpg scan_box=36,1746,105,1847 size=478x700 on=G03
2026-12-02 13:22:55 UTC  CROP  P37 P37_c01.jpg scan_box=1302,2165,1468,2236 size=700x299 on=G04
2026-12-02 13:24:20 UTC  READINGS  places=21 letters=41 seen_sha256=3e882b357e9cfef54b5b0b7cadd73bfe34eff0cc6f613f48ea4a0266a102b7c7
2026-12-02 13:28:08 UTC  CROP  P19 P19_c02.jpg scan_box=657,977,1115,1083 size=700x162 on=G02
2026-12-02 13:28:08 UTC  CROP  P23 P23_c02.jpg scan_box=660,1362,785,1441 size=700x442 on=G03
2026-12-02 13:31:39 UTC  APPLY  places=21 changed=11 page_sha256=5ac27eba2207dde5b20c3154a5ca117892829a9901b50d5a5156e1a817b3d675 answers_sha256=c881d625c8c88f04fe05d3ea695fc850aa668c82f568590cb97eddb433fecf05 unknown_commands=0
2026-12-02 13:31:40 UTC  DONE  all conditions hold
2026-12-02 13:33:44 UTC  APPLY  places=21 changed=11 page_sha256=5ac27eba2207dde5b20c3154a5ca117892829a9901b50d5a5156e1a817b3d675 answers_sha256=11730dc4eaf33def651fb08e768e0f0f443b4d810e8c3d4a162728b724c84eda unknown_commands=0
2026-12-02 13:33:44 UTC  DONE  all conditions hold
2026-12-02 13:38:08 UTC  DONE  all conditions hold
```
