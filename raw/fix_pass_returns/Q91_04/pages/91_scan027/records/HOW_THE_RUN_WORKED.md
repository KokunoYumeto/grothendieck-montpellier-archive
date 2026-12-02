# How the run worked: Q91_04_91_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_04_91_027

Page: cote 91, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |
| kept, without a close-up | 3 |

Changed without a close-up: P19 (none (G02 x0.75)).

## The log

```
2026-12-02 12:53:00 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=32
2026-12-02 12:54:26 UTC  CROP  P02 P02_c01.jpg scan_box=1217,92,1442,209 size=700x364
2026-12-02 12:54:26 UTC  CROP  P05 P05_c01.jpg scan_box=969,320,1325,464 size=700x283
2026-12-02 12:54:26 UTC  CROP  P07 P07_c01.jpg scan_box=326,532,458,616 size=700x445
2026-12-02 12:54:27 UTC  CROP  P08 P08_c01.jpg scan_box=866,534,975,606 size=700x462
2026-12-02 12:54:27 UTC  CROP  P09 P09_c01.jpg scan_box=1104,517,1490,606 size=700x161
2026-12-02 12:54:27 UTC  CROP  P12 P12_c01.jpg scan_box=1032,578,1345,668 size=700x201 on=G01
2026-12-02 12:54:27 UTC  CROP  P12 P12_c02.jpg scan_box=1331,572,1677,670 size=700x198 on=G01
2026-12-02 12:54:28 UTC  CROP  P14 P14_c01.jpg scan_box=1342,726,1584,819 size=700x269
2026-12-02 12:54:28 UTC  CROP  P15 P15_c01.jpg scan_box=330,871,979,997 size=700x136
2026-12-02 12:54:28 UTC  CROP  P16 P16_c01.jpg scan_box=312,1009,538,1096 size=700x269
2026-12-02 12:54:28 UTC  CROP  P17 P17_c01.jpg scan_box=763,1002,916,1095 size=700x425
2026-12-02 12:54:28 UTC  CROP  P23 P23_c01.jpg scan_box=551,1463,955,1605 size=700x246
2026-12-02 12:54:29 UTC  CROP  P23 P23_c02.jpg scan_box=953,1430,1374,1588 size=700x263
2026-12-02 12:54:29 UTC  CROP  P23 P23_c03.jpg scan_box=1368,1406,1671,1573 size=700x386
2026-12-02 12:54:29 UTC  CROP  P25 P25_c01.jpg scan_box=359,1802,784,1881 size=700x130
2026-12-02 12:54:29 UTC  CROP  P26 P26_c01.jpg scan_box=1020,1769,1439,1858 size=700x149
2026-12-02 12:54:30 UTC  CROP  P27 P27_c01.jpg scan_box=637,1894,852,1967 size=700x238
2026-12-02 12:54:30 UTC  CROP  P29 P29_c01.jpg scan_box=521,2012,678,2110 size=700x437
2026-12-02 12:54:30 UTC  CROP  P31 P31_c01.jpg scan_box=852,2085,945,2132 size=700x354
2026-12-02 12:54:31 UTC  CROP  P33 P33_c01.jpg scan_box=33,741,311,1056 size=618x700
2026-12-02 12:54:31 UTC  CROP  P34 P34_c01.jpg scan_box=34,1159,364,1699 size=428x700 on=page.jpg
2026-12-02 12:54:31 UTC  CROP  P35 P35_c01.jpg scan_box=30,1691,372,2120 size=558x700 on=page.jpg
2026-12-02 12:54:32 UTC  CROP  P36 P36_c01.jpg scan_box=49,417,349,681 size=700x616 on=page.jpg
2026-12-02 12:56:29 UTC  READINGS  places=23 letters=45 seen_sha256=53b0543c6469ff72d56339038fcd26170dc57d57869ab7772f77db625d3d4f33
2026-12-02 12:58:09 UTC  CROP  P23 P23_c04.jpg scan_box=1500,1524,1656,1599 size=700x337
2026-12-02 12:58:10 UTC  CROP  X01 X01_c01.jpg scan_box=300,327,610,433 size=700x239 on=G01
2026-12-02 12:58:10 UTC  CROP  X02 X02_c01.jpg scan_box=866,646,1028,740 size=700x406 on=G01
2026-12-02 12:58:11 UTC  CROP  X04 X04_c01.jpg scan_box=1230,1873,1428,1958 size=700x301 on=G04
2026-12-02 13:00:41 UTC  APPLY  places=23 changed=20 page_sha256=c4e33648bb0619f5ad1248844b22ebd002aee0ed4620c13f601bf01b3d1bd1c6 answers_sha256=1e5e9e45f15ae6fd0981891ff4a8a6edadc1015172aaca77c598d818e0208c18 unknown_commands=0
2026-12-02 13:00:42 UTC  DONE  all conditions hold
2026-12-02 13:30:36 UTC  DONE  all conditions hold
```
