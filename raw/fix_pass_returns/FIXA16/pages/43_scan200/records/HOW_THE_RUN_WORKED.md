# How the run worked: FIXA16_43_200

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA16_43_200

Page: cote 43, scan 200. Written by tools/done.py from out/progress.log, 2026-12-01 11:33:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 11:03:11 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=11
2026-12-01 11:03:40 UTC  CROP  P01 P01_c01.jpg scan_box=243,48,712,121 size=700x109
2026-12-01 11:03:41 UTC  CROP  P02 P02_c01.jpg scan_box=834,41,1202,120 size=700x150
2026-12-01 11:03:41 UTC  CROP  P02 P02_c02.jpg scan_box=1285,248,1644,321 size=700x142
2026-12-01 11:03:42 UTC  CROP  P03 P03_c01.jpg scan_box=279,143,508,254 size=700x339
2026-12-01 11:03:42 UTC  CROP  P03 P03_c02.jpg scan_box=596,144,881,253 size=700x268
2026-12-01 11:03:43 UTC  CROP  P04 P04_c01.jpg scan_box=280,299,567,407 size=700x263
2026-12-01 11:03:43 UTC  CROP  P04 P04_c02.jpg scan_box=618,299,956,415 size=700x240
2026-12-01 11:03:59 UTC  CROP  P05 P05_c01.jpg scan_box=308,455,614,554 size=700x226
2026-12-01 11:03:59 UTC  CROP  P05 P05_c02.jpg scan_box=661,441,1049,554 size=700x204
2026-12-01 11:03:59 UTC  CROP  P06 P06_c01.jpg scan_box=222,588,555,691 size=700x217
2026-12-01 11:04:00 UTC  CROP  P06 P06_c02.jpg scan_box=615,582,826,697 size=700x382
2026-12-01 11:04:00 UTC  CROP  P06 P06_c03.jpg scan_box=36,731,188,834 size=700x474
2026-12-01 11:04:00 UTC  CROP  P06 P06_c04.jpg scan_box=201,723,584,833 size=700x201
2026-12-01 11:04:01 UTC  CROP  P06 P06_c05.jpg scan_box=542,709,774,823 size=700x344
2026-12-01 11:04:21 UTC  CROP  P06 P06_c06.jpg scan_box=843,690,1188,818 size=700x260
2026-12-01 11:04:21 UTC  CROP  P06 P06_c07.jpg scan_box=35,839,196,929 size=700x391
2026-12-01 11:04:22 UTC  CROP  P06 P06_c08.jpg scan_box=218,828,531,928 size=700x224
2026-12-01 11:04:22 UTC  CROP  P06 P06_c09.jpg scan_box=745,827,901,916 size=700x399
2026-12-01 11:04:23 UTC  CROP  P06 P06_c10.jpg scan_box=865,808,1189,918 size=700x238
2026-12-01 11:04:23 UTC  CROP  P07 P07_c01.jpg scan_box=302,996,400,1089 size=700x664 on=G03
2026-12-01 11:04:24 UTC  CROP  P08 P08_c01.jpg scan_box=473,1165,694,1248 size=700x263
2026-12-01 11:04:47 UTC  CROP  P09 P09_c01.jpg scan_box=288,1380,1094,1492 size=700x97
2026-12-01 11:04:47 UTC  CROP  P10 P10_c01.jpg scan_box=219,1585,901,1685 size=700x103
2026-12-01 11:04:47 UTC  CROP  P10 P10_c02.jpg scan_box=314,1665,739,1759 size=700x155
2026-12-01 11:04:48 UTC  CROP  P10 P10_c03.jpg scan_box=1061,1596,1630,1789 size=700x237
2026-12-01 11:04:48 UTC  CROP  P10 P10_c04.jpg scan_box=236,1779,930,2021 size=700x244
2026-12-01 11:04:49 UTC  CROP  P10 P10_c05.jpg scan_box=939,1779,1672,2023 size=700x233
2026-12-01 11:05:04 UTC  CROP  P10 P10_c06.jpg scan_box=1053,1878,1668,2058 size=700x205 on=page.jpg
2026-12-01 11:05:04 UTC  CROP  P11 P11_c01.jpg scan_box=1184,2048,1569,2147 size=700x180
2026-12-01 11:05:05 UTC  CROP  P12 P12_c01.jpg scan_box=1053,1004,1543,1165 size=700x230 on=G03
2026-12-01 11:05:05 UTC  CROP  P05 P05_c03.jpg scan_box=377,456,509,538 size=700x435
2026-12-01 11:05:06 UTC  CROP  P06 P06_c11.jpg scan_box=102,746,167,814 size=669x700
2026-12-01 11:05:06 UTC  CROP  P06 P06_c12.jpg scan_box=122,842,182,928 size=488x700
2026-12-01 11:05:06 UTC  CROP  P10 P10_c07.jpg scan_box=1155,1715,1594,1775 size=700x96
2026-12-01 11:06:06 UTC  READINGS  places=12 letters=22 seen_sha256=82d81256d7acf4bc45dc44379df2d35bb2a2e0817b418d7ceb5cc0b4fb496933
2026-12-01 11:07:13 UTC  CROP  P04 P04_c03.jpg scan_box=280,312,937,406 size=700x100
2026-12-01 11:07:13 UTC  CROP  P10 P10_c08.jpg scan_box=1076,1940,1661,2021 size=700x97
2026-12-01 11:07:56 UTC  APPLY  places=12 changed=11 page_sha256=95457ce21af9b01afb7311173dde18f6aecb8cd6af7b8ad13e4022b0bdf49f00 answers_sha256=0a22a089b7d3175b9a93dc27304c2e452a1af4b4fb63160b32eb437c480db96e unknown_commands=2
2026-12-01 11:08:20 UTC  APPLY  places=12 changed=11 page_sha256=f0d1fcc01281041e848de44086ae14c8594ea99739b3025b9bd9d473e57ee636 answers_sha256=e12866e839d7128476eda19360b0fed1fbb2c9ceea55e3029269b8eeb9dec9e3 unknown_commands=0
2026-12-01 11:08:39 UTC  DONE  all conditions hold
2026-12-01 11:33:59 UTC  DONE  all conditions hold
```
