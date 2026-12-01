# How the run worked: P79_18_79_208

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_18_79_208

Page: cote 79, scan 208. Written by tools/done.py from out/progress.log, 2026-12-01 18:40:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 18:34:36 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=24
2026-12-01 18:35:42 UTC  CROP  P03 P03_c01.jpg scan_box=600,156,687,223 size=700x539
2026-12-01 18:35:43 UTC  CROP  P03 P03_c02.jpg scan_box=862,150,932,206 size=700x560
2026-12-01 18:35:43 UTC  CROP  P01 P01_c01.jpg scan_box=279,78,357,140 size=700x556
2026-12-01 18:35:43 UTC  CROP  P02 P02_c01.jpg scan_box=895,76,1013,130 size=700x320
2026-12-01 18:35:44 UTC  CROP  P05 P05_c01.jpg scan_box=636,299,834,377 size=700x276
2026-12-01 18:35:44 UTC  CROP  P06 P06_c01.jpg scan_box=557,378,821,444 size=700x175
2026-12-01 18:35:45 UTC  CROP  P06 P06_c02.jpg scan_box=915,359,1126,426 size=700x222
2026-12-01 18:35:45 UTC  CROP  P08 P08_c01.jpg scan_box=454,638,634,720 size=700x319
2026-12-01 18:35:46 UTC  CROP  P08 P08_c02.jpg scan_box=729,632,907,707 size=700x295
2026-12-01 18:35:46 UTC  CROP  P09 P09_c01.jpg scan_box=754,928,899,1002 size=700x357
2026-12-01 18:35:46 UTC  CROP  P09 P09_c02.jpg scan_box=1147,882,1290,976 size=700x460
2026-12-01 18:35:47 UTC  CROP  P10 P10_c01.jpg scan_box=572,1092,807,1229 size=700x408
2026-12-01 18:35:48 UTC  CROP  P10 P10_c02.jpg scan_box=1354,1152,1646,1257 size=700x252
2026-12-01 18:35:49 UTC  CROP  P11 P11_c01.jpg scan_box=297,1387,415,1469 size=700x486
2026-12-01 18:35:50 UTC  CROP  P12 P12_c01.jpg scan_box=305,1445,506,1567 size=700x425
2026-12-01 18:35:51 UTC  CROP  P14 P14_c01.jpg scan_box=605,1562,763,1633 size=700x315 on=G04
2026-12-01 18:35:52 UTC  CROP  P14 P14_c02.jpg scan_box=952,1512,1061,1584 size=700x462
2026-12-01 18:35:53 UTC  CROP  P15 P15_c01.jpg scan_box=912,1724,1144,1810 size=700x259
2026-12-01 18:35:53 UTC  CROP  P16 P16_c01.jpg scan_box=1239,1688,1320,1769 size=700x700
2026-12-01 18:35:54 UTC  CROP  P18 P18_c01.jpg scan_box=300,1880,520,1952 size=700x229
2026-12-01 18:35:54 UTC  CROP  P20 P20_c01.jpg scan_box=1281,1777,1397,1868 size=700x549
2026-12-01 18:35:55 UTC  CROP  P22 P22_c01.jpg scan_box=586,1980,787,2101 size=700x421
2026-12-01 18:35:55 UTC  CROP  P22 P22_c02.jpg scan_box=923,2087,1092,2189 size=700x422
2026-12-01 18:35:55 UTC  CROP  P22 P22_c03.jpg scan_box=1170,1936,1462,2037 size=700x242
2026-12-01 18:36:35 UTC  READINGS  places=18 letters=34 seen_sha256=c846ad44a50fed50a4b43d43e44d2b3268be928c4b1ac19e4848ad6c2e872bf0
2026-12-01 18:37:34 UTC  CROP  P03 P03_c03.jpg scan_box=287,159,407,236 size=700x449
2026-12-01 18:40:29 UTC  APPLY  places=18 changed=8 page_sha256=edad0b4e6e76481af791cc6dc8bca163742b7874f73df77de8027ac75951d897 answers_sha256=1b8961ed6eea7d4e5a3480aa25dfa90a0bb042d2a17a6b43af28fecc81f1089d unknown_commands=0
2026-12-01 18:40:29 UTC  DONE  all conditions hold
```
