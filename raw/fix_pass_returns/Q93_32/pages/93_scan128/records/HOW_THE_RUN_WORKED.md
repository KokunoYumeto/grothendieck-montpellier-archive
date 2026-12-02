# How the run worked: Q93_32_93_128

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_32_93_128

Page: cote 93, scan 128. Written by tools/done.py from out/progress.log, 2026-12-02 09:17:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:57:56 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=19
2026-12-02 09:00:28 UTC  CROP  P01 P01_c01.jpg scan_box=183,38,353,130 size=700x379
2026-12-02 09:00:28 UTC  CROP  P03 P03_c01.jpg scan_box=731,40,1037,103 size=700x144
2026-12-02 09:00:28 UTC  CROP  P04 P04_c01.jpg scan_box=607,91,911,172 size=700x187
2026-12-02 09:00:28 UTC  CROP  P05 P05_c01.jpg scan_box=507,190,717,439 size=590x700
2026-12-02 09:00:28 UTC  CROP  P07 P07_c01.jpg scan_box=1299,471,1504,552 size=700x277
2026-12-02 09:00:29 UTC  CROP  P09 P09_c01.jpg scan_box=1060,551,1292,628 size=700x232
2026-12-02 09:00:29 UTC  CROP  P10 P10_c01.jpg scan_box=1161,689,1488,791 size=700x218
2026-12-02 09:00:29 UTC  CROP  P11 P11_c01.jpg scan_box=530,819,769,894 size=700x220
2026-12-02 09:00:29 UTC  CROP  P12 P12_c01.jpg scan_box=1231,1228,1519,1336 size=700x262
2026-12-02 09:00:29 UTC  CROP  P12 P12_c02.jpg scan_box=287,957,979,1046 size=700x90
2026-12-02 09:00:29 UTC  CROP  P13 P13_c01.jpg scan_box=426,1409,607,1467 size=700x224 on=G05
2026-12-02 09:00:29 UTC  CROP  P13 P13_c02.jpg scan_box=602,1465,1021,1541 size=700x127 on=G05
2026-12-02 09:00:30 UTC  CROP  P15 P15_c01.jpg scan_box=654,1509,1182,1586 size=700x102
2026-12-02 09:00:30 UTC  CROP  P16 P16_c01.jpg scan_box=338,1689,428,1756 size=700x521
2026-12-02 09:00:30 UTC  CROP  P17 P17_c01.jpg scan_box=336,1763,436,1836 size=700x511
2026-12-02 09:00:30 UTC  CROP  P20 P20_c01.jpg scan_box=66,1362,303,1762 size=415x700 on=page.jpg
2026-12-02 09:00:30 UTC  CROP  P21 P21_c01.jpg scan_box=70,553,299,1108 size=289x700 on=page.jpg
2026-12-02 09:00:30 UTC  CROP  P22 P22_c01.jpg scan_box=70,1111,303,1418 size=531x700 on=page.jpg
2026-12-02 09:00:31 UTC  CROP  P23 P23_c01.jpg scan_box=66,40,303,591 size=301x700 on=page.jpg
2026-12-02 09:01:37 UTC  CROP  P20 P20_c02.jpg scan_box=70,1130,299,1754 size=257x700 on=page.jpg
2026-12-02 09:01:38 UTC  CROP  P21 P21_c02.jpg scan_box=81,243,292,805 size=263x700 on=page.jpg
2026-12-02 09:02:13 UTC  READINGS  places=17 letters=34 seen_sha256=70f4be7c978632846b2bdd579547e304ba3f42ff14d0025abe43b050b8dc5bcb
2026-12-02 09:04:08 UTC  CROP  P20 P20_c03.jpg scan_box=70,251,144,491 size=216x700 on=page.jpg
2026-12-02 09:04:08 UTC  CROP  X01 X01_c01.jpg scan_box=261,42,346,127 size=700x700 on=G01
2026-12-02 09:04:08 UTC  CROP  X02 X02_c01.jpg scan_box=607,547,689,619 size=700x615 on=G02
2026-12-02 09:04:08 UTC  CROP  X03 X03_c01.jpg scan_box=746,1759,899,1840 size=700x371 on=G05
2026-12-02 09:04:09 UTC  CROP  X04 X04_c01.jpg scan_box=676,1839,869,1918 size=700x287 on=G05
2026-12-02 09:05:49 UTC  APPLY  places=17 changed=12 page_sha256=f088919d6a846c9b68da4976029f1211d0e41097fb58c8aefebacd70fdb91b84 answers_sha256=eb865613eed6627508c4f09e5672c985a02914b505406cdb314ded89318c6653 unknown_commands=0
2026-12-02 09:05:49 UTC  DONE  all conditions hold
2026-12-02 09:17:11 UTC  DONE  all conditions hold
```
