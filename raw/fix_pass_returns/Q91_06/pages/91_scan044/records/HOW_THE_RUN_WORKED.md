# How the run worked: Q91_06_91_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_06_91_044

Page: cote 91, scan 44. Written by tools/done.py from out/progress.log, 2026-12-03 09:09:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 6 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| changed, without a close-up | 2 |
| kept, on a close-up | 6 |

Changed without a close-up: P27 (none (G05 x1.00)), P28 (none (G06 x1.00)).

## The log

```
2026-12-03 08:49:29 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=28
2026-12-03 08:52:38 UTC  CROP  P03 P03_c01.jpg scan_box=647,233,996,393 size=700x321
2026-12-03 08:52:38 UTC  CROP  P05 P05_c01.jpg scan_box=1057,399,1650,485 size=700x102
2026-12-03 08:52:39 UTC  CROP  P08 P08_c01.jpg scan_box=1477,558,1671,637 size=700x285
2026-12-03 08:52:39 UTC  CROP  P09 P09_c01.jpg scan_box=644,619,1191,695 size=700x97 on=G02
2026-12-03 08:52:39 UTC  CROP  P10 P10_c01.jpg scan_box=1189,610,1555,716 size=700x203 on=G02
2026-12-03 08:52:39 UTC  CROP  P12 P12_c01.jpg scan_box=588,829,989,893 size=700x112
2026-12-03 08:52:39 UTC  CROP  P13 P13_c01.jpg scan_box=647,925,830,987 size=700x237
2026-12-03 08:52:39 UTC  CROP  P14 P14_c01.jpg scan_box=865,974,1588,1043 size=700x67
2026-12-03 08:52:39 UTC  CROP  P16 P16_c01.jpg scan_box=1338,1015,1500,1093 size=700x337
2026-12-03 08:52:40 UTC  CROP  P17 P17_c01.jpg scan_box=775,1210,886,1283 size=700x460
2026-12-03 08:52:40 UTC  CROP  P18 P18_c01.jpg scan_box=1216,1199,1469,1281 size=700x227
2026-12-03 08:52:40 UTC  CROP  P19 P19_c01.jpg scan_box=1114,1284,1345,1357 size=700x221
2026-12-03 08:52:40 UTC  CROP  P20 P20_c01.jpg scan_box=1073,1328,1280,1399 size=700x240
2026-12-03 08:52:40 UTC  CROP  P21 P21_c01.jpg scan_box=1011,1405,1251,1488 size=700x242
2026-12-03 08:52:40 UTC  CROP  P22 P22_c01.jpg scan_box=836,1863,1106,1933 size=700x181
2026-12-03 08:52:41 UTC  CROP  P23 P23_c01.jpg scan_box=1445,1891,1618,1945 size=700x218
2026-12-03 08:52:41 UTC  CROP  P24 P24_c01.jpg scan_box=1188,1847,1445,1912 size=700x177
2026-12-03 08:52:41 UTC  CROP  P25 P25_c01.jpg scan_box=1505,1948,1648,2017 size=700x338
2026-12-03 08:52:41 UTC  CROP  P26 P26_c01.jpg scan_box=1361,1987,1591,2056 size=700x210
2026-12-03 08:52:41 UTC  CROP  P29 P29_c01.jpg scan_box=15,301,401,629 size=700x595 on=page.jpg
2026-12-03 08:52:41 UTC  CROP  P29 P29_c02.jpg scan_box=45,616,396,708 size=700x183 on=G02
2026-12-03 08:52:41 UTC  CROP  P30 P30_c01.jpg scan_box=57,1415,752,1705 size=700x292 on=page.jpg
2026-12-03 08:52:42 UTC  CROP  P30 P30_c02.jpg scan_box=34,1648,771,1999 size=700x333 on=page.jpg
2026-12-03 08:54:38 UTC  CROP  P29 P29_c03.jpg scan_box=63,1136,640,1274 size=700x167 on=G03
2026-12-03 08:54:38 UTC  CROP  X01 X01_c01.jpg scan_box=786,1560,1447,1705 size=700x154 on=page.jpg
2026-12-03 08:56:40 UTC  READINGS  places=23 letters=46 seen_sha256=d6674b8266674fd34accbda93ae2fce3e8a60243c4124db7fe294d3cb8414c51
2026-12-03 09:00:23 UTC  CROP  X02 X02_c01.jpg scan_box=792,1009,934,1069 size=700x296 on=G03
2026-12-03 09:00:23 UTC  CROP  X03 X03_c01.jpg scan_box=1334,2035,1521,2109 size=700x277 on=G05
2026-12-03 09:06:49 UTC  APPLY-STOPPED  rows P03 and P29 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 09:07:08 UTC  APPLY  places=23 changed=20 page_sha256=7573094b37418c891a35adfe43407093f8d270902325e7ae5235a0aa09ac0515 answers_sha256=0902d50baeeead727e0c420f88fa0252956d7c48558d8da08328a7141c6d6cc0 unknown_commands=0
2026-12-03 09:07:08 UTC  DONE  all conditions hold
2026-12-03 09:09:02 UTC  DONE  all conditions hold
```
