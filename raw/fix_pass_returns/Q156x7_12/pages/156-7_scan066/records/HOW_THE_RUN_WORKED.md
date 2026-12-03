# How the run worked: Q156x7_12_156-7_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_12_156-7_066

Page: cote 156-7, scan 66. Written by tools/done.py from out/progress.log, 2026-12-03 14:58:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:53:13 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=19
2026-12-03 14:54:47 UTC  CROP  P01 P01_c01.jpg scan_box=487,200,605,294 size=700x558
2026-12-03 14:54:48 UTC  CROP  P01 P01_c02.jpg scan_box=595,132,720,199 size=700x375
2026-12-03 14:54:48 UTC  CROP  P02 P02_c01.jpg scan_box=992,381,1195,513 size=700x455
2026-12-03 14:54:48 UTC  CROP  P02 P02_c02.jpg scan_box=479,527,843,621 size=700x181
2026-12-03 14:54:48 UTC  CROP  P02 P02_c03.jpg scan_box=616,433,759,520 size=700x426
2026-12-03 14:54:48 UTC  CROP  P03 P03_c01.jpg scan_box=488,617,684,684 size=700x239
2026-12-03 14:54:48 UTC  CROP  P04 P04_c01.jpg scan_box=1288,584,1375,666 size=700x660
2026-12-03 14:54:49 UTC  CROP  P05 P05_c01.jpg scan_box=541,689,870,761 size=700x153
2026-12-03 14:54:49 UTC  CROP  P06 P06_c01.jpg scan_box=436,759,890,833 size=700x114
2026-12-03 14:54:49 UTC  CROP  P10 P10_c01.jpg scan_box=628,1268,950,1393 size=700x272
2026-12-03 14:54:49 UTC  CROP  P11 P11_c01.jpg scan_box=522,1385,665,1462 size=700x377
2026-12-03 14:54:49 UTC  CROP  P13 P13_c01.jpg scan_box=1144,1552,1247,1664 size=644x700
2026-12-03 14:54:50 UTC  CROP  P14 P14_c01.jpg scan_box=615,1748,885,1868 size=700x311
2026-12-03 14:54:50 UTC  CROP  P15 P15_c01.jpg scan_box=254,1967,466,2041 size=700x244
2026-12-03 14:54:50 UTC  CROP  P16 P16_c01.jpg scan_box=822,1953,1230,2086 size=700x228
2026-12-03 14:54:50 UTC  CROP  P17 P17_c01.jpg scan_box=830,2073,1089,2167 size=700x254
2026-12-03 14:54:50 UTC  CROP  P18 P18_c01.jpg scan_box=520,2156,623,2265 size=661x700
2026-12-03 14:54:50 UTC  CROP  P18 P18_c02.jpg scan_box=898,2153,970,2239 size=586x700
2026-12-03 14:54:51 UTC  CROP  X01 X01_c01.jpg scan_box=1373,1347,1580,1430 size=700x281 on=G04
2026-12-03 14:56:18 UTC  READINGS  places=14 letters=24 seen_sha256=52c7266bd8e110d7ca8da323db46a441e2280068ca5b1549bb7974188416c5d2
2026-12-03 14:57:43 UTC  CROP  X02 X02_c01.jpg scan_box=1087,2059,1449,2159 size=700x193 on=G05
2026-12-03 14:58:48 UTC  APPLY  places=14 changed=9 page_sha256=e1807f57a0dbbc0269d8997f4d249b71f12467ca3ea8e43e8869e50b78d42a8d answers_sha256=e09e8255ef048e9a1ac8aa8c92f065a0cd0706ff5fa33d04bb21752d0d82c5bd unknown_commands=0
2026-12-03 14:58:49 UTC  DONE  all conditions hold
```
