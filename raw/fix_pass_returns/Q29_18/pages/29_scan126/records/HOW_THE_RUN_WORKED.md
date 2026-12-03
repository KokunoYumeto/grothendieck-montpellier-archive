# How the run worked: Q29_18_29_126

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_18_29_126

Page: cote 29, scan 126. Written by tools/done.py from out/progress.log, 2026-12-03 16:11:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:02:48 UTC  PLACES  places=11 pictures=8 his=0 placed_by_map=26
2026-12-03 16:04:16 UTC  CROP  P01 P01_c01.jpg scan_box=629,254,827,325 size=700x251
2026-12-03 16:04:17 UTC  CROP  P01 P01_c02.jpg scan_box=826,254,1084,327 size=700x198
2026-12-03 16:04:17 UTC  CROP  P05 P05_c01.jpg scan_box=373,506,465,571 size=700x495
2026-12-03 16:04:18 UTC  CROP  P09 P09_c01.jpg scan_box=514,623,696,690 size=700x258
2026-12-03 16:04:18 UTC  CROP  P12 P12_c01.jpg scan_box=780,734,1317,783 size=700x64
2026-12-03 16:04:19 UTC  CROP  P13 P13_c01.jpg scan_box=1100,852,1501,930 size=700x136
2026-12-03 16:04:20 UTC  CROP  P15 P15_c01.jpg scan_box=608,1017,661,1080 size=589x700
2026-12-03 16:04:20 UTC  CROP  P16 P16_c01.jpg scan_box=744,1016,981,1085 size=700x204
2026-12-03 16:04:21 UTC  CROP  P19 P19_c01.jpg scan_box=1282,1612,1571,1679 size=700x162
2026-12-03 16:04:21 UTC  CROP  P21 P21_c01.jpg scan_box=503,1775,770,1836 size=700x160
2026-12-03 16:04:22 UTC  CROP  P22 P22_c01.jpg scan_box=1013,1820,1278,1894 size=700x195
2026-12-03 16:04:23 UTC  CROP  P24 P24_c01.jpg scan_box=452,1881,864,1945 size=700x109
2026-12-03 16:04:23 UTC  CROP  P03 P03_c01.jpg scan_box=682,364,897,422 size=700x189 on=G01
2026-12-03 16:05:21 UTC  READINGS  places=11 letters=22 seen_sha256=1c97fdf8d8da738cacc52c68889913ebe8e3d26f1c82d4bc2c6616e0bf32cb2d
2026-12-03 16:08:40 UTC  CROP  X01 X01_c01.jpg scan_box=782,1665,834,1736 size=513x700 on=G07
2026-12-03 16:08:41 UTC  CROP  P18 P18_c01.jpg scan_box=1479,1458,1587,1523 size=700x421 on=G06
2026-12-03 16:08:41 UTC  CROP  P23 P23_c01.jpg scan_box=1581,1821,1649,1891 size=680x700 on=G08
2026-12-03 16:10:40 UTC  APPLY  places=11 changed=3 page_sha256=0305626d928b354d767aca735efbf7f8a056023f2c6c7ab73a9679811b56b2e4 answers_sha256=f8ac289d3805933118090c8e3d282a23c000c0ad19fb8f45784e72434b5380b8 unknown_commands=0
2026-12-03 16:10:41 UTC  DONE  all conditions hold
2026-12-03 16:11:23 UTC  DONE  all conditions hold
```
