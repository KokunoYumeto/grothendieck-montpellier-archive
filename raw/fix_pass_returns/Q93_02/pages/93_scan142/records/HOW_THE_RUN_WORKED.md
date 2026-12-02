# How the run worked: Q93_02_93_142

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_02_93_142

Page: cote 93, scan 142. Written by tools/done.py from out/progress.log, 2026-12-02 09:04:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| open | 5 |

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
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:33 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=30
2026-12-02 08:24:06 UTC  CROP  P01 P01_c01.jpg scan_box=645,184,845,290 size=700x371
2026-12-02 08:24:06 UTC  CROP  P02 P02_c01.jpg scan_box=1059,239,1240,305 size=700x255
2026-12-02 08:24:07 UTC  CROP  P03 P03_c01.jpg scan_box=431,309,587,395 size=700x386
2026-12-02 08:24:07 UTC  CROP  P05 P05_c01.jpg scan_box=1373,394,1553,479 size=700x331
2026-12-02 08:24:07 UTC  CROP  P07 P07_c01.jpg scan_box=631,575,688,649 size=539x700
2026-12-02 08:24:07 UTC  CROP  P09 P09_c01.jpg scan_box=943,647,1150,707 size=700x203
2026-12-02 08:24:07 UTC  CROP  P11 P11_c01.jpg scan_box=655,716,875,798 size=700x261
2026-12-02 08:24:07 UTC  CROP  P13 P13_c01.jpg scan_box=1168,683,1450,768 size=700x211
2026-12-02 08:24:07 UTC  CROP  P14 P14_c01.jpg scan_box=563,834,826,968 size=700x357
2026-12-02 08:24:08 UTC  CROP  P14 P14_c02.jpg scan_box=837,813,970,895 size=700x432
2026-12-02 08:24:08 UTC  CROP  P15 P15_c01.jpg scan_box=532,971,645,1119 size=534x700
2026-12-02 08:24:08 UTC  CROP  P17 P17_c01.jpg scan_box=1037,1096,1229,1222 size=700x459
2026-12-02 08:24:08 UTC  CROP  P17 P17_c02.jpg scan_box=1244,1036,1462,1121 size=700x273
2026-12-02 08:24:08 UTC  CROP  P18 P18_c01.jpg scan_box=566,1276,1069,1387 size=700x154
2026-12-02 08:24:08 UTC  CROP  P19 P19_c01.jpg scan_box=1217,1343,1544,1428 size=700x182
2026-12-02 08:24:08 UTC  CROP  P20 P20_c01.jpg scan_box=646,1439,726,1524 size=659x700
2026-12-02 08:24:09 UTC  CROP  P22 P22_c01.jpg scan_box=275,1586,420,1675 size=700x430
2026-12-02 08:24:09 UTC  CROP  P23 P23_c01.jpg scan_box=580,1655,700,1734 size=700x461
2026-12-02 08:24:09 UTC  CROP  P24 P24_c01.jpg scan_box=594,1736,691,1820 size=700x606
2026-12-02 08:24:09 UTC  CROP  P24 P24_c02.jpg scan_box=953,1720,1094,1810 size=700x447
2026-12-02 08:24:09 UTC  CROP  P25 P25_c01.jpg scan_box=269,1843,365,1903 size=700x438 on=G05
2026-12-02 08:24:09 UTC  CROP  P26 P26_c01.jpg scan_box=747,1890,1064,1980 size=700x199
2026-12-02 08:24:09 UTC  CROP  P28 P28_c01.jpg scan_box=1497,1943,1576,2023 size=691x700
2026-12-02 08:24:10 UTC  CROP  P29 P29_c01.jpg scan_box=565,2051,653,2122 size=700x565
2026-12-02 08:25:58 UTC  READINGS  places=21 letters=42 seen_sha256=fb615ef49aa8609ae38ee6ad554990ce5e4da89c4266bf4a27f33ac66e1ed1dc
2026-12-02 08:31:07 UTC  APPLY  places=21 changed=7 page_sha256=17ced2cee3b76711432e99a2a596012ccf118b617e3d2d6fc34252599015cd68 answers_sha256=79d8d3b002f1cbbe4c0d8f6fcc24d60157565ffc63ecbffaa7f8d17ffcdc3d07 unknown_commands=0
2026-12-02 08:31:08 UTC  DONE  all conditions hold
2026-12-02 09:04:56 UTC  DONE  all conditions hold
```
