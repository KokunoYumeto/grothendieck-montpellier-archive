# How the run worked: Q157x4_70_157-4_352

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_70_157-4_352

Page: cote 157-4, scan 352. Written by tools/done.py from out/progress.log, 2026-12-03 16:25:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:15:13 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=21
2026-12-03 16:17:04 UTC  CROP  P01 P01_c01.jpg scan_box=1330,195,1513,294 size=700x379
2026-12-03 16:17:04 UTC  CROP  P02 P02_c01.jpg scan_box=630,433,763,507 size=700x389
2026-12-03 16:17:04 UTC  CROP  P03 P03_c01.jpg scan_box=972,386,1106,469 size=700x434
2026-12-03 16:17:04 UTC  CROP  P04 P04_c01.jpg scan_box=1453,454,1535,535 size=700x691
2026-12-03 16:17:04 UTC  CROP  P06 P06_c01.jpg scan_box=237,738,461,840 size=700x319
2026-12-03 16:17:04 UTC  CROP  P08 P08_c01.jpg scan_box=1064,978,1656,1164 size=700x220 on=G02
2026-12-03 16:17:05 UTC  CROP  P09 P09_c01.jpg scan_box=552,1111,659,1191 size=700x523 on=G02
2026-12-03 16:17:05 UTC  CROP  P10 P10_c01.jpg scan_box=243,1182,874,1645 size=700x514
2026-12-03 16:17:05 UTC  CROP  P10 P10_c02.jpg scan_box=866,1144,1546,1599 size=700x468
2026-12-03 16:17:05 UTC  CROP  P15 P15_c01.jpg scan_box=1439,1532,1611,1626 size=700x383
2026-12-03 16:17:05 UTC  CROP  P17 P17_c01.jpg scan_box=280,1985,412,2070 size=700x451
2026-12-03 16:17:06 UTC  CROP  P18 P18_c01.jpg scan_box=786,2048,1215,2149 size=700x165
2026-12-03 16:17:06 UTC  CROP  P19 P19_c01.jpg scan_box=605,2157,693,2247 size=684x700
2026-12-03 16:17:06 UTC  CROP  P20 P20_c01.jpg scan_box=617,2229,712,2325 size=693x700
2026-12-03 16:17:06 UTC  CROP  P22 P22_c01.jpg scan_box=30,1062,246,1468 size=372x700 on=G03
2026-12-03 16:19:25 UTC  CROP  P09 P09_c02.jpg scan_box=651,1104,756,1190 size=700x573 on=G03
2026-12-03 16:20:38 UTC  READINGS  places=14 letters=14 seen_sha256=79356958c2bda6db97aa84c9b0c878641085ec54a0fd996226ae6d5661a6aca0
2026-12-03 16:23:39 UTC  CROP  X01 X01_c01.jpg scan_box=748,590,843,653 size=700x464 on=G01
2026-12-03 16:25:05 UTC  APPLY  places=14 changed=14 page_sha256=46854202f15ca57eb3b6020cf922761d0aeabbfa9cb1018da7c616ebda2592d7 answers_sha256=bf48e0fe5b9454800211237704b500be85194d21d9df66b2515ff122c8c00e38 unknown_commands=0
2026-12-03 16:25:06 UTC  DONE  all conditions hold
```
