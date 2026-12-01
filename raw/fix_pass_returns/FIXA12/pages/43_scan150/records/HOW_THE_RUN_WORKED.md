# How the run worked: FIXA12_43_150

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA12_43_150

Page: cote 43, scan 150. Written by tools/done.py from out/progress.log, 2026-12-01 11:08:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:58:31 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=0
2026-12-01 10:59:04 UTC  CROP  P10 P10_c01.jpg scan_box=682,644,779,700 size=700x404
2026-12-01 10:59:04 UTC  CROP  P10 P10_c02.jpg scan_box=938,905,1086,964 size=700x279
2026-12-01 10:59:05 UTC  CROP  P10 P10_c03.jpg scan_box=969,1053,1097,1099 size=700x252
2026-12-01 10:59:05 UTC  CROP  P16 P16_c01.jpg scan_box=918,1641,1046,1699 size=700x317
2026-12-01 10:59:06 UTC  CROP  P01 P01_c01.jpg scan_box=277,75,681,159 size=700x146
2026-12-01 10:59:06 UTC  CROP  P02 P02_c01.jpg scan_box=609,163,771,260 size=700x419 on=G01
2026-12-01 10:59:28 UTC  CROP  P03 P03_c01.jpg scan_box=305,271,469,361 size=700x384
2026-12-01 10:59:28 UTC  CROP  P04 P04_c01.jpg scan_box=300,360,471,454 size=700x385
2026-12-01 10:59:29 UTC  CROP  P05 P05_c01.jpg scan_box=741,487,829,561 size=700x589 on=G02
2026-12-01 10:59:29 UTC  CROP  P06 P06_c01.jpg scan_box=878,481,1089,569 size=700x292 on=G02
2026-12-01 10:59:30 UTC  CROP  P07 P07_c01.jpg scan_box=621,626,831,704 size=700x260
2026-12-01 10:59:30 UTC  CROP  P08 P08_c01.jpg scan_box=1347,559,1671,727 size=700x363 on=page.jpg
2026-12-01 10:59:47 UTC  CROP  P09 P09_c01.jpg scan_box=619,722,957,812 size=700x186
2026-12-01 10:59:48 UTC  CROP  P10 P10_c04.jpg scan_box=491,880,678,966 size=700x322
2026-12-01 10:59:48 UTC  CROP  P10 P10_c05.jpg scan_box=679,882,928,973 size=700x256
2026-12-01 10:59:49 UTC  CROP  P10 P10_c06.jpg scan_box=1091,879,1270,975 size=700x375
2026-12-01 10:59:49 UTC  CROP  P10 P10_c07.jpg scan_box=493,1034,697,1126 size=700x316
2026-12-01 10:59:50 UTC  CROP  P10 P10_c08.jpg scan_box=688,1031,956,1121 size=700x235
2026-12-01 10:59:50 UTC  CROP  P10 P10_c09.jpg scan_box=1098,1026,1282,1127 size=700x384
2026-12-01 11:00:08 UTC  CROP  P10 P10_c10.jpg scan_box=580,966,622,1047 size=363x700
2026-12-01 11:00:09 UTC  CROP  P10 P10_c11.jpg scan_box=808,965,845,1041 size=341x700
2026-12-01 11:00:09 UTC  CROP  P10 P10_c12.jpg scan_box=1147,962,1186,1033 size=385x700
2026-12-01 11:00:10 UTC  CROP  P11 P11_c01.jpg scan_box=1252,1225,1470,1352 size=700x408 on=page.jpg
2026-12-01 11:00:10 UTC  CROP  P12 P12_c01.jpg scan_box=1488,1229,1671,1355 size=700x482 on=page.jpg
2026-12-01 11:00:11 UTC  CROP  P13 P13_c01.jpg scan_box=865,1392,934,1476 size=575x700
2026-12-01 11:00:35 UTC  CROP  P14 P14_c01.jpg scan_box=355,1503,423,1577 size=643x700
2026-12-01 11:00:36 UTC  CROP  P15 P15_c01.jpg scan_box=790,1516,895,1582 size=700x440
2026-12-01 11:00:36 UTC  CROP  P16 P16_c02.jpg scan_box=592,1617,782,1709 size=700x339
2026-12-01 11:00:37 UTC  CROP  P16 P16_c03.jpg scan_box=766,1620,905,1715 size=700x478
2026-12-01 11:00:37 UTC  CROP  P16 P16_c04.jpg scan_box=1055,1619,1210,1715 size=700x434
2026-12-01 11:00:38 UTC  CROP  P16 P16_c05.jpg scan_box=1201,1622,1334,1720 size=700x516
2026-12-01 11:00:38 UTC  CROP  P17 P17_c01.jpg scan_box=922,1842,1174,1925 size=700x231
2026-12-01 11:03:03 UTC  CROP  P18 P18_c01.jpg scan_box=526,1953,607,2020 size=700x579
2026-12-01 11:03:50 UTC  READINGS  places=18 letters=28 seen_sha256=e49c5a7d8265cf82aa77405eb1c6fb8b8880381a7a92503e3094421f26283975
2026-12-01 11:06:43 UTC  APPLY  places=18 changed=8 page_sha256=08642103c93f9c5766985fddb0e3e8c3cdb7b7dfc1c8b911a8e1c65616d62a30 answers_sha256=cd546a29b9a839eea0c19e3ce3f1e27c898e6859710a4e1f7f545b5360a54f60 unknown_commands=0
2026-12-01 11:06:59 UTC  DONE  all conditions hold
2026-12-01 11:08:07 UTC  DONE  all conditions hold
```
