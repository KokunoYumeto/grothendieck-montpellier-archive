# How the run worked: Q156x9_09_156-9_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_09_156-9_046

Page: cote 156-9, scan 46. Written by tools/done.py from out/progress.log, 2026-12-03 15:46:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: X02 (none (G03 x0.78)).

## The log

```
2026-12-03 15:34:14 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=19
2026-12-03 15:37:17 UTC  CROP  P03 P03_c01.jpg scan_box=799,270,1222,407 size=700x227
2026-12-03 15:37:18 UTC  CROP  P04 P04_c01.jpg scan_box=765,464,890,570 size=700x594
2026-12-03 15:37:18 UTC  CROP  P05 P05_c01.jpg scan_box=264,761,569,885 size=700x285
2026-12-03 15:37:18 UTC  CROP  P06 P06_c01.jpg scan_box=682,762,826,871 size=700x530
2026-12-03 15:37:19 UTC  CROP  P07 P07_c01.jpg scan_box=1237,681,1651,803 size=700x206
2026-12-03 15:37:19 UTC  CROP  P08 P08_c01.jpg scan_box=1312,788,1562,861 size=700x204
2026-12-03 15:37:19 UTC  CROP  P09 P09_c01.jpg scan_box=298,897,537,995 size=700x287
2026-12-03 15:37:19 UTC  CROP  P10 P10_c01.jpg scan_box=949,1236,1209,1335 size=700x267
2026-12-03 15:37:20 UTC  CROP  P11 P11_c01.jpg scan_box=1250,1240,1361,1331 size=700x574
2026-12-03 15:37:20 UTC  CROP  P12 P12_c01.jpg scan_box=1111,1319,1232,1423 size=700x602
2026-12-03 15:37:20 UTC  CROP  P15 P15_c01.jpg scan_box=512,1573,679,1668 size=700x398
2026-12-03 15:37:21 UTC  CROP  P15 P15_c02.jpg scan_box=707,1647,1048,1748 size=700x207
2026-12-03 15:37:21 UTC  CROP  P16 P16_c01.jpg scan_box=440,1744,622,1860 size=700x446
2026-12-03 15:37:21 UTC  CROP  P17 P17_c01.jpg scan_box=1342,1969,1631,2096 size=700x308
2026-12-03 15:37:21 UTC  CROP  P18 P18_c01.jpg scan_box=1082,2191,1271,2302 size=700x411
2026-12-03 15:37:22 UTC  CROP  P19 P19_c01.jpg scan_box=1114,2266,1407,2355 size=700x213
2026-12-03 15:37:22 UTC  CROP  P20 P20_c01.jpg scan_box=108,1529,557,2054 size=599x700 on=page.jpg
2026-12-03 15:37:22 UTC  CROP  P20 P20_c02.jpg scan_box=4,1897,400,2358 size=601x700 on=page.jpg
2026-12-03 15:40:27 UTC  READINGS  places=16 letters=30 seen_sha256=125119cd02f9f8850c8e419d8daca99565a2daa0f018b9c13a1ebb34b688b614
2026-12-03 15:43:04 UTC  CROP  X01 X01_c01.jpg scan_box=1004,1031,1120,1087 size=700x338 on=G02
2026-12-03 15:43:04 UTC  CROP  X03 X03_c01.jpg scan_box=303,1461,433,1562 size=700x544 on=G03
2026-12-03 15:45:39 UTC  APPLY  places=16 changed=13 page_sha256=a1c6609d3ef2114cc4bb9f647f463f3355e8ae5d55e34123217b16f10d28d375 answers_sha256=10a1f937d7421188d0923fe5b66cc2604c32d34f10d0a4cfae1f89ffd536f1f8 unknown_commands=0
2026-12-03 15:45:39 UTC  DONE  all conditions hold
2026-12-03 15:46:31 UTC  DONE  all conditions hold
```
