# How the run worked: Q156x2_03_156-2_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_03_156-2_015

Page: cote 156-2, scan 15. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:31 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=21
2026-12-03 15:31:00 UTC  CROP  P03 P03_c01.jpg scan_box=1115,345,1475,433 size=700x171
2026-12-03 15:31:00 UTC  CROP  P05 P05_c01.jpg scan_box=473,489,762,596 size=700x259
2026-12-03 15:31:01 UTC  CROP  P05 P05_c02.jpg scan_box=1021,476,1276,585 size=700x299
2026-12-03 15:31:01 UTC  CROP  P06 P06_c01.jpg scan_box=1327,375,1655,483 size=700x230
2026-12-03 15:31:01 UTC  CROP  P07 P07_c01.jpg scan_box=868,547,1113,649 size=700x291
2026-12-03 15:31:02 UTC  CROP  P08 P08_c01.jpg scan_box=684,686,1087,767 size=700x141
2026-12-03 15:31:02 UTC  CROP  P09 P09_c01.jpg scan_box=556,818,905,1117 size=700x600
2026-12-03 15:31:02 UTC  CROP  P09 P09_c02.jpg scan_box=948,803,1272,1017 size=700x462
2026-12-03 15:31:02 UTC  CROP  P09 P09_c03.jpg scan_box=966,993,1191,1126 size=700x414
2026-12-03 15:31:03 UTC  CROP  P09 P09_c04.jpg scan_box=1195,902,1604,1032 size=700x222
2026-12-03 15:31:03 UTC  CROP  P11 P11_c01.jpg scan_box=1185,1188,1338,1309 size=700x554
2026-12-03 15:31:03 UTC  CROP  P12 P12_c01.jpg scan_box=1363,1161,1550,1268 size=700x401
2026-12-03 15:31:04 UTC  CROP  P14 P14_c01.jpg scan_box=249,1704,827,1837 size=700x161
2026-12-03 15:31:04 UTC  CROP  P15 P15_c01.jpg scan_box=1218,1635,1300,1721 size=667x700
2026-12-03 15:31:04 UTC  CROP  P16 P16_c01.jpg scan_box=640,1826,1004,1946 size=700x231
2026-12-03 15:31:05 UTC  CROP  P16 P16_c02.jpg scan_box=989,1809,1324,1970 size=700x336
2026-12-03 15:31:05 UTC  CROP  P18 P18_c01.jpg scan_box=257,2163,508,2296 size=700x371 on=G06
2026-12-03 15:31:05 UTC  CROP  P19 P19_c01.jpg scan_box=770,2088,1171,2210 size=700x213
2026-12-03 15:31:06 UTC  CROP  P19 P19_c02.jpg scan_box=1075,2079,1349,2183 size=700x266
2026-12-03 15:31:06 UTC  CROP  P20 P20_c01.jpg scan_box=791,2290,966,2343 size=700x212
2026-12-03 15:31:06 UTC  CROP  P21 P21_c01.jpg scan_box=1162,2163,1473,2289 size=700x284
2026-12-03 15:31:06 UTC  CROP  P21 P21_c02.jpg scan_box=1447,2131,1662,2266 size=700x440
2026-12-03 15:31:07 UTC  CROP  P22 P22_c01.jpg scan_box=19,922,454,1321 size=700x642 on=page.jpg
2026-12-03 15:31:07 UTC  CROP  P24 P24_c01.jpg scan_box=136,948,450,1171 size=700x497
2026-12-03 15:31:07 UTC  CROP  P24 P24_c02.jpg scan_box=48,1077,406,1311 size=700x458
2026-12-03 15:33:33 UTC  READINGS  places=18 letters=36 seen_sha256=7af4e7be99815979cdf3279bed7076c24ec91cfe2fbb7023505e2c6b2533afb7
2026-12-03 15:36:34 UTC  APPLY  places=18 changed=7 page_sha256=9bbdd303989eef595a0bdc4e0b863f6c0f5544557de9dda5a95e47ff30c2f871 answers_sha256=1ef5bd20844e36ea96e7883b24696066cf79d8698c04d5caf898881c64681e50 unknown_commands=0
2026-12-03 15:36:35 UTC  DONE  all conditions hold
2026-12-03 15:56:37 UTC  DONE  all conditions hold
```
