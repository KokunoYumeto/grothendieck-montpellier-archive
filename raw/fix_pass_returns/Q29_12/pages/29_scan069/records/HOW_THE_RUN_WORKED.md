# How the run worked: Q29_12_29_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_12_29_069

Page: cote 29, scan 69. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:53 UTC  PLACES  places=15 pictures=3 his=6 placed_by_map=13
2026-12-03 15:18:41 UTC  CROP  P01 P01_c01.jpg scan_box=1012,191,1263,264 size=700x204
2026-12-03 15:18:41 UTC  CROP  P02 P02_c01.jpg scan_box=1417,179,1534,274 size=700x568
2026-12-03 15:18:41 UTC  CROP  P03 P03_c01.jpg scan_box=476,271,587,337 size=700x416
2026-12-03 15:18:42 UTC  CROP  P04 P04_c01.jpg scan_box=728,237,1056,330 size=700x198
2026-12-03 15:18:42 UTC  CROP  P05 P05_c01.jpg scan_box=944,363,1038,431 size=700x506
2026-12-03 15:18:42 UTC  CROP  P06 P06_c01.jpg scan_box=1358,378,1456,436 size=700x414
2026-12-03 15:18:43 UTC  CROP  P07 P07_c01.jpg scan_box=973,715,1484,850 size=700x185
2026-12-03 15:18:43 UTC  CROP  P08 P08_c01.jpg scan_box=557,1573,671,1640 size=700x411
2026-12-03 15:18:43 UTC  CROP  P09 P09_c01.jpg scan_box=612,1651,833,1710 size=700x187
2026-12-03 15:18:43 UTC  CROP  P10 P10_c01.jpg scan_box=1437,1614,1537,1693 size=700x553
2026-12-03 15:18:44 UTC  CROP  P13 P13_c01.jpg scan_box=678,1873,934,1977 size=700x284
2026-12-03 15:18:44 UTC  CROP  P13 P13_c02.jpg scan_box=945,1881,1343,2047 size=700x292
2026-12-03 15:18:44 UTC  CROP  P14 P14_c01.jpg scan_box=36,337,330,534 size=700x469 on=G01
2026-12-03 15:18:44 UTC  CROP  P15 P15_c01.jpg scan_box=136,537,501,763 size=700x433 on=G02
2026-12-03 15:18:45 UTC  CROP  P16 P16_c01.jpg scan_box=184,1148,638,1430 size=700x435 on=G02
2026-12-03 15:18:45 UTC  CROP  P17 P17_c01.jpg scan_box=52,1891,187,1992 size=700x524 on=G03
2026-12-03 15:20:29 UTC  READINGS  places=15 letters=25 seen_sha256=4c1045257e26352a7a7c25f69b78866037ee4b49174059aae7d0238fb6af55ca
2026-12-03 15:22:10 UTC  CROP  P15 P15_c02.jpg scan_box=232,679,495,775 size=700x256 on=G02
2026-12-03 15:22:11 UTC  CROP  P07 P07_c02.jpg scan_box=673,439,779,505 size=700x436 on=G01
2026-12-03 15:24:00 UTC  APPLY  places=15 changed=5 page_sha256=c722703e42ff12c40be14e3de908d66e66dc27506aae3076c68c518c1be9ffa0 answers_sha256=a3ac8c0b65a4159607aead5747c0637b2fa19d5f26685b2ca233319b88ad747d unknown_commands=0
2026-12-03 15:24:00 UTC  DONE  all conditions hold
```
