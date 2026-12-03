# How the run worked: Q157x1_21_157-1_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_21_157-1_104

Page: cote 157-1, scan 104. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:56:57 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=21
2026-12-03 15:58:08 UTC  CROP  P01 P01_c01.jpg scan_box=470,202,613,324 size=700x597
2026-12-03 15:58:08 UTC  CROP  P01 P01_c02.jpg scan_box=898,198,1124,321 size=700x381
2026-12-03 15:58:08 UTC  CROP  P01 P01_c03.jpg scan_box=467,319,640,431 size=700x453
2026-12-03 15:58:09 UTC  CROP  P02 P02_c01.jpg scan_box=309,450,735,528 size=700x128
2026-12-03 15:58:09 UTC  CROP  P04 P04_c01.jpg scan_box=285,598,691,709 size=700x191
2026-12-03 15:58:09 UTC  CROP  P04 P04_c02.jpg scan_box=685,559,1207,686 size=700x170
2026-12-03 15:58:09 UTC  CROP  P07 P07_c01.jpg scan_box=887,848,1050,903 size=700x236
2026-12-03 15:58:10 UTC  CROP  P10 P10_c01.jpg scan_box=682,991,1140,1133 size=700x217
2026-12-03 15:58:10 UTC  CROP  P10 P10_c02.jpg scan_box=1141,951,1668,1100 size=700x198
2026-12-03 15:58:10 UTC  CROP  P13 P13_c01.jpg scan_box=659,1308,776,1419 size=700x664
2026-12-03 15:58:11 UTC  CROP  P14 P14_c01.jpg scan_box=1206,1340,1508,1455 size=700x267
2026-12-03 15:58:11 UTC  CROP  P15 P15_c01.jpg scan_box=308,1544,679,1651 size=700x202
2026-12-03 15:58:11 UTC  CROP  P19 P19_c01.jpg scan_box=689,2279,781,2337 size=700x441
2026-12-03 15:58:11 UTC  CROP  P20 P20_c01.jpg scan_box=880,2273,949,2332 size=700x599
2026-12-03 15:58:11 UTC  CROP  P22 P22_c01.jpg scan_box=81,73,152,155 size=606x700 on=G01
2026-12-03 16:00:13 UTC  READINGS  places=11 letters=11 seen_sha256=b8be904ad766d19bd0ee4c914c95b0c79dd2d763632a94e06aea7df65001b934
2026-12-03 16:01:55 UTC  CROP  X01 X01_c01.jpg scan_box=787,1964,911,2040 size=700x429 on=G03
2026-12-03 16:02:56 UTC  APPLY  places=11 changed=7 page_sha256=e38e82f83aa1cb6f8fbb5440af1f937ebd0a74188ec267e277f726b93c8205b2 answers_sha256=1637e7da3ac491fbc91d84b319a38fc40bd26c5e740066dafec21b107db606c2 unknown_commands=0
2026-12-03 16:02:56 UTC  DONE  all conditions hold
```
