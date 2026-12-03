# How the run worked: Q157x5_91_157-5_455

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_91_157-5_455

Page: cote 157-5, scan 455. Written by tools/done.py from out/progress.log, 2026-12-03 15:04:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:58:01 UTC  PLACES  places=19 pictures=3 his=0 placed_by_map=40
2026-12-03 14:59:23 UTC  CROP  P06 P06_c01.jpg scan_box=1450,299,1663,359 size=700x197
2026-12-03 14:59:23 UTC  CROP  P07 P07_c01.jpg scan_box=436,394,705,485 size=700x237
2026-12-03 14:59:23 UTC  CROP  P08 P08_c01.jpg scan_box=967,421,1261,519 size=700x233
2026-12-03 14:59:24 UTC  CROP  P11 P11_c01.jpg scan_box=1173,568,1274,659 size=700x631
2026-12-03 14:59:24 UTC  CROP  P12 P12_c01.jpg scan_box=224,747,351,833 size=700x474
2026-12-03 14:59:24 UTC  CROP  P13 P13_c01.jpg scan_box=794,647,1260,788 size=700x212
2026-12-03 14:59:24 UTC  CROP  P14 P14_c01.jpg scan_box=919,736,1127,826 size=700x303
2026-12-03 14:59:24 UTC  CROP  P16 P16_c01.jpg scan_box=269,1028,426,1104 size=700x339
2026-12-03 14:59:25 UTC  CROP  P18 P18_c01.jpg scan_box=1047,1084,1167,1188 size=700x607
2026-12-03 14:59:25 UTC  CROP  P19 P19_c01.jpg scan_box=1163,1087,1486,1195 size=700x234
2026-12-03 14:59:25 UTC  CROP  P20 P20_c01.jpg scan_box=320,1233,888,1346 size=700x139
2026-12-03 14:59:25 UTC  CROP  P21 P21_c01.jpg scan_box=912,1184,1039,1279 size=700x524
2026-12-03 14:59:26 UTC  CROP  P23 P23_c01.jpg scan_box=476,1286,703,1386 size=700x308
2026-12-03 14:59:26 UTC  CROP  P26 P26_c01.jpg scan_box=791,1510,893,1620 size=649x700
2026-12-03 14:59:26 UTC  CROP  P28 P28_c01.jpg scan_box=438,1628,631,1729 size=700x366
2026-12-03 14:59:26 UTC  CROP  P29 P29_c01.jpg scan_box=1372,1530,1557,1649 size=700x450
2026-12-03 14:59:26 UTC  CROP  P31 P31_c01.jpg scan_box=426,1715,579,1793 size=700x357
2026-12-03 14:59:27 UTC  CROP  P38 P38_c01.jpg scan_box=684,2041,950,2170 size=700x339
2026-12-03 14:59:27 UTC  CROP  P41 P41_c01.jpg scan_box=7,1196,375,1564 size=700x700 on=page.jpg
2026-12-03 15:01:25 UTC  READINGS  places=19 letters=19 seen_sha256=2687147d87ae17c77a3ca2b4d9291486fdc723de54265b21fd31fe0f4b15117f
2026-12-03 15:01:55 UTC  CROP  P08 P08_c02.jpg scan_box=252,510,359,575 size=700x425
2026-12-03 15:03:05 UTC  CROP  X01 X01_c01.jpg scan_box=243,1196,510,1288 size=700x241 on=G02
2026-12-03 15:04:21 UTC  APPLY  places=19 changed=12 page_sha256=1a0369ad23e62f91b9c7c7a4131220a4492efb2bd353a61761fc72ddf123bdfe answers_sha256=aa0b02a78516bbfe9622c1811f93a465a77297771c03b5eb51531678e74b46c9 unknown_commands=0
2026-12-03 15:04:21 UTC  DONE  all conditions hold
```
