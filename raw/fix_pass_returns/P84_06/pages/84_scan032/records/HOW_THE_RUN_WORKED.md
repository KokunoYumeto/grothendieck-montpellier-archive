# How the run worked: P84_06_84_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_06_84_032

Page: cote 84, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 08:12:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:07:24 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=25
2026-12-02 08:08:01 UTC  CROP  P02 P02_c01.jpg scan_box=481,134,603,213 size=700x453
2026-12-02 08:08:01 UTC  CROP  P02 P02_c02.jpg scan_box=611,144,718,226 size=700x536
2026-12-02 08:08:02 UTC  CROP  P02 P02_c03.jpg scan_box=783,141,959,213 size=700x286
2026-12-02 08:08:02 UTC  CROP  P03 P03_c01.jpg scan_box=556,268,693,338 size=700x358
2026-12-02 08:08:02 UTC  CROP  P03 P03_c02.jpg scan_box=886,241,1087,333 size=700x320
2026-12-02 08:08:02 UTC  CROP  P04 P04_c01.jpg scan_box=675,539,791,608 size=700x416
2026-12-02 08:08:02 UTC  CROP  P04 P04_c02.jpg scan_box=866,535,1063,615 size=700x284
2026-12-02 08:08:02 UTC  CROP  P05 P05_c01.jpg scan_box=392,663,612,744 size=700x258
2026-12-02 08:08:02 UTC  CROP  P06 P06_c01.jpg scan_box=754,664,857,744 size=700x544
2026-12-02 08:08:03 UTC  CROP  P08 P08_c01.jpg scan_box=875,850,1012,923 size=700x373
2026-12-02 08:08:03 UTC  CROP  P09 P09_c01.jpg scan_box=1238,943,1495,1025 size=700x223
2026-12-02 08:08:03 UTC  CROP  P10 P10_c01.jpg scan_box=764,1094,1022,1175 size=700x220
2026-12-02 08:08:03 UTC  CROP  P11 P11_c01.jpg scan_box=718,1203,934,1291 size=700x285
2026-12-02 08:08:03 UTC  CROP  P12 P12_c01.jpg scan_box=1122,1194,1267,1269 size=700x362
2026-12-02 08:08:03 UTC  CROP  P16 P16_c01.jpg scan_box=1484,1299,1657,1376 size=700x312
2026-12-02 08:08:04 UTC  CROP  P17 P17_c01.jpg scan_box=1462,1383,1646,1471 size=700x335
2026-12-02 08:08:04 UTC  CROP  P18 P18_c01.jpg scan_box=1442,1540,1671,1626 size=700x263
2026-12-02 08:08:04 UTC  CROP  P19 P19_c01.jpg scan_box=507,1677,709,1754 size=700x267
2026-12-02 08:08:04 UTC  CROP  P21 P21_c01.jpg scan_box=257,1981,454,2059 size=700x277
2026-12-02 08:08:04 UTC  CROP  P22 P22_c01.jpg scan_box=255,2071,480,2165 size=700x292
2026-12-02 08:08:04 UTC  CROP  P23 P23_c01.jpg scan_box=878,2068,1061,2144 size=700x291
2026-12-02 08:08:04 UTC  CROP  P25 P25_c01.jpg scan_box=1381,2156,1635,2223 size=700x185
2026-12-02 08:09:09 UTC  READINGS  places=23 letters=46 seen_sha256=7233f0b05bda2a649cf583d701486f4f721a44b238b20879df657ad896c382ed
2026-12-02 08:10:24 UTC  CROP  P14 P14_c01.jpg scan_box=443,1328,687,1421 size=700x267
2026-12-02 08:10:24 UTC  CROP  P19 P19_c02.jpg scan_box=608,1885,791,1948 size=700x241 on=G05
2026-12-02 08:10:24 UTC  CROP  P07 P07_c01.jpg scan_box=255,897,456,972 size=700x261
2026-12-02 08:10:24 UTC  CROP  P24 P24_c01.jpg scan_box=1040,2156,1291,2223 size=700x187
2026-12-02 08:12:10 UTC  APPLY  places=23 changed=7 page_sha256=f90d68290013939c011ac4c6636cf1ff270274a327fdf7d57d9e9b93a150f5b4 answers_sha256=e0a9b8fa5f8f3bb1fdf9659509d1f66e4a2c59d182288495ddf75f5068f43dd4 unknown_commands=0
2026-12-02 08:12:10 UTC  DONE  all conditions hold
```
