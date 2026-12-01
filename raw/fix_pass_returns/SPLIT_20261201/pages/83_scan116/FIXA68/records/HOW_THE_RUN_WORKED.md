# How the run worked: FIXA68_83_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA68_83_116

Page: cote 83, scan 116. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:21:24 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=12
2026-12-01 15:21:47 UTC  CROP  P01 P01_c01.jpg scan_box=629,185,717,295 size=560x700
2026-12-01 15:21:47 UTC  CROP  P01 P01_c02.jpg scan_box=944,190,1155,303 size=700x375
2026-12-01 15:21:47 UTC  CROP  P02 P02_c01.jpg scan_box=801,366,917,458 size=700x555
2026-12-01 15:21:47 UTC  CROP  P03 P03_c01.jpg scan_box=599,455,866,589 size=700x351
2026-12-01 15:21:47 UTC  CROP  P04 P04_c01.jpg scan_box=774,844,972,915 size=700x251
2026-12-01 15:21:47 UTC  CROP  P05 P05_c01.jpg scan_box=770,953,1021,1044 size=700x254
2026-12-01 15:21:47 UTC  CROP  P06 P06_c01.jpg scan_box=1372,1058,1542,1141 size=700x342
2026-12-01 15:21:47 UTC  CROP  P08 P08_c01.jpg scan_box=405,1297,529,1384 size=700x491
2026-12-01 15:21:48 UTC  CROP  P09 P09_c01.jpg scan_box=644,1289,745,1381 size=700x638
2026-12-01 15:21:48 UTC  CROP  P11 P11_c01.jpg scan_box=1059,1266,1198,1358 size=700x463
2026-12-01 15:21:48 UTC  CROP  P13 P13_c01.jpg scan_box=432,1650,520,1725 size=700x597
2026-12-01 15:21:48 UTC  CROP  P16 P16_c01.jpg scan_box=287,2056,690,2143 size=700x151
2026-12-01 15:21:48 UTC  CROP  P17 P17_c01.jpg scan_box=948,2002,1167,2099 size=700x310
2026-12-01 15:21:51 UTC  READINGS  places=12 letters=19 seen_sha256=a54d979173020e94785e2690b3e2cd3fec2ee864d8ae9f22ea0ee2114ef6f33e
2026-12-01 15:22:29 UTC  CROP  P17 P17_c02.jpg scan_box=1116,2013,1166,2060 size=700x658
2026-12-01 15:22:30 UTC  CROP  P05 P05_c02.jpg scan_box=404,951,670,1049 size=700x258
2026-12-01 15:22:30 UTC  CROP  P06 P06_c02.jpg scan_box=1444,1054,1531,1121 size=700x539
2026-12-01 15:22:34 UTC  APPLY  places=12 changed=4 page_sha256=2bafd60c82251b7dfaee2678ef01867049b8ba99cc75178bea5effe312d59ab5 answers_sha256=37415fee752c1400b3759e0598391130384aeb0bb8fc6c2ecf692b9d4083811b unknown_commands=0
2026-12-01 15:22:37 UTC  DONE  all conditions hold
2026-12-01 15:39:39 UTC  DONE  all conditions hold
```
