# How the run worked: FIXA66_83_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA66_83_095

Page: cote 83, scan 95. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:21:41 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=13
2026-12-01 15:22:09 UTC  CROP  P01 P01_c01.jpg scan_box=1161,106,1521,193 size=700x169
2026-12-01 15:22:09 UTC  CROP  P02 P02_c01.jpg scan_box=738,203,828,249 size=700x358
2026-12-01 15:22:09 UTC  CROP  P04 P04_c01.jpg scan_box=355,850,664,1001 size=700x342
2026-12-01 15:22:09 UTC  CROP  P04 P04_c02.jpg scan_box=374,997,779,1108 size=700x192
2026-12-01 15:22:09 UTC  CROP  P04 P04_c03.jpg scan_box=1084,925,1477,1010 size=700x151
2026-12-01 15:22:09 UTC  CROP  P05 P05_c01.jpg scan_box=704,1273,1139,1417 size=700x232
2026-12-01 15:22:09 UTC  CROP  P06 P06_c01.jpg scan_box=531,1411,1009,1499 size=700x129
2026-12-01 15:22:09 UTC  CROP  P07 P07_c01.jpg scan_box=290,1676,562,1827 size=700x389
2026-12-01 15:22:09 UTC  CROP  P08 P08_c01.jpg scan_box=763,1702,862,1783 size=700x573
2026-12-01 15:22:09 UTC  CROP  P09 P09_c01.jpg scan_box=932,1692,1079,1782 size=700x429
2026-12-01 15:22:09 UTC  CROP  P10 P10_c01.jpg scan_box=541,1982,676,2049 size=700x347
2026-12-01 15:22:09 UTC  CROP  P11 P11_c01.jpg scan_box=632,2033,791,2105 size=700x317
2026-12-01 15:22:09 UTC  CROP  P11 P11_c02.jpg scan_box=839,2024,966,2092 size=700x375
2026-12-01 15:22:09 UTC  CROP  P12 P12_c01.jpg scan_box=409,2123,666,2196 size=700x199
2026-12-01 15:22:09 UTC  CROP  P12 P12_c02.jpg scan_box=646,2113,994,2192 size=700x159
2026-12-01 15:22:09 UTC  CROP  P12 P12_c03.jpg scan_box=1053,2082,1292,2165 size=700x243
2026-12-01 15:22:09 UTC  CROP  P13 P13_c01.jpg scan_box=849,2180,1095,2240 size=700x171
2026-12-01 15:22:09 UTC  CROP  P14 P14_c01.jpg scan_box=756,2262,1118,2327 size=700x126
2026-12-01 15:22:10 UTC  CROP  P15 P15_c01.jpg scan_box=26,1375,297,1578 size=700x524 on=G03
2026-12-01 15:22:10 UTC  CROP  P15 P15_c02.jpg scan_box=32,1500,259,1791 size=546x700 on=G03
2026-12-01 15:22:41 UTC  READINGS  places=14 letters=26 seen_sha256=8222829ba748d0d8480ff6ad105c3ee0f83632245c9d5f868250e745ebd0c63a
2026-12-01 15:22:59 UTC  CROP  P02 P02_c02.jpg scan_box=578,194,836,266 size=700x195
2026-12-01 15:23:00 UTC  CROP  P02 P02_c03.jpg scan_box=1379,286,1531,355 size=700x318
2026-12-01 15:23:00 UTC  CROP  P09 P09_c02.jpg scan_box=1082,1689,1421,1793 size=700x215
2026-12-01 15:23:00 UTC  CROP  P12 P12_c04.jpg scan_box=415,2114,1007,2204 size=700x106
2026-12-01 15:23:00 UTC  CROP  P14 P14_c02.jpg scan_box=745,2271,1116,2330 size=700x111
2026-12-01 15:24:06 UTC  APPLY  places=14 changed=7 page_sha256=6d119b24b9fe62e76deab74d60e0ee83dd89bff95877236f6016ea117172b367 answers_sha256=12b8b3152b1372798ba900228df7d5084bbb2ab89d6e560c2b2ece639b73e350 unknown_commands=0
2026-12-01 15:24:07 UTC  DONE  all conditions hold
2026-12-01 15:43:55 UTC  DONE  all conditions hold
```
