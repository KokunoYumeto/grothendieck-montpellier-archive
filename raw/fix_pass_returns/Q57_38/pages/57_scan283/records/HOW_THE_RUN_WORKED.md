# How the run worked: Q57_38_57_283

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_38_57_283

Page: cote 57, scan 283. Written by tools/done.py from out/progress.log, 2026-12-03 20:48:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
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
| INK | 4 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:40:12 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=15
2026-12-03 20:40:29 UTC  CROP  P01 P01_c01.jpg scan_box=983,113,1285,230 size=700x271
2026-12-03 20:40:29 UTC  CROP  P01 P01_c02.jpg scan_box=455,225,1185,306 size=700x78
2026-12-03 20:40:29 UTC  CROP  P02 P02_c01.jpg scan_box=946,295,1206,419 size=700x334
2026-12-03 20:40:29 UTC  CROP  P03 P03_c01.jpg scan_box=1378,413,1656,498 size=700x214
2026-12-03 20:40:29 UTC  CROP  P04 P04_c01.jpg scan_box=207,614,579,716 size=700x192 on=G02
2026-12-03 20:40:29 UTC  CROP  P05 P05_c01.jpg scan_box=739,609,995,697 size=700x241 on=G02
2026-12-03 20:40:29 UTC  CROP  P06 P06_c01.jpg scan_box=1096,601,1254,682 size=700x359 on=G02
2026-12-03 20:40:29 UTC  CROP  P08 P08_c01.jpg scan_box=1181,771,1404,888 size=700x367
2026-12-03 20:40:29 UTC  CROP  P09 P09_c01.jpg scan_box=379,976,769,1087 size=700x199
2026-12-03 20:40:29 UTC  CROP  P09 P09_c02.jpg scan_box=766,965,1216,1099 size=700x208
2026-12-03 20:40:29 UTC  CROP  P10 P10_c01.jpg scan_box=1249,1042,1541,1137 size=700x228
2026-12-03 20:40:29 UTC  CROP  P11 P11_c01.jpg scan_box=222,1288,644,1410 size=700x202
2026-12-03 20:40:30 UTC  CROP  P12 P12_c01.jpg scan_box=436,1496,994,1605 size=700x137
2026-12-03 20:40:30 UTC  CROP  P12 P12_c02.jpg scan_box=990,1476,1310,1606 size=700x284
2026-12-03 20:40:30 UTC  CROP  P15 P15_c01.jpg scan_box=646,2036,1161,2135 size=700x135
2026-12-03 20:40:30 UTC  CROP  P15 P15_c02.jpg scan_box=1158,2035,1437,2119 size=700x211
2026-12-03 20:40:30 UTC  CROP  P15 P15_c03.jpg scan_box=1424,2015,1660,2114 size=700x294
2026-12-03 20:40:30 UTC  CROP  P16 P16_c01.jpg scan_box=1293,0,1682,221 size=700x398
2026-12-03 20:40:30 UTC  CROP  P18 P18_c01.jpg scan_box=869,251,1175,389 size=700x316
2026-12-03 20:42:12 UTC  READINGS  places=14 letters=27 seen_sha256=aed61f4eabf2d6d7f0aecc9a33bc5d0075e43a5deeebf3fbfe0616c190da5272
2026-12-03 20:42:49 UTC  APPLY  places=14 changed=5 page_sha256=2ac654129d65ba9678105bac9b295fb71250ddd2c7a64cb8cc6d1418b316405c answers_sha256=f0bb84f7d615180d9f915bd43817155ae780d6ab688d9b6eebe514b881332ff2 unknown_commands=0
2026-12-03 20:42:49 UTC  DONE  all conditions hold
2026-12-03 20:48:10 UTC  DONE  all conditions hold
```
