# How the run worked: Q157x5_29_157-5_148

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_29_157-5_148

Page: cote 157-5, scan 148. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:33 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=16
2026-12-03 15:46:34 UTC  CROP  P03 P03_c01.jpg scan_box=727,317,913,378 size=700x230
2026-12-03 15:46:34 UTC  CROP  P04 P04_c01.jpg scan_box=1289,261,1674,372 size=700x202
2026-12-03 15:46:34 UTC  CROP  P05 P05_c01.jpg scan_box=398,414,607,506 size=700x308
2026-12-03 15:46:35 UTC  CROP  P07 P07_c01.jpg scan_box=1282,624,1485,723 size=700x341
2026-12-03 15:46:35 UTC  CROP  P09 P09_c01.jpg scan_box=967,998,1167,1093 size=700x332
2026-12-03 15:46:35 UTC  CROP  P10 P10_c01.jpg scan_box=259,1194,509,1296 size=700x286
2026-12-03 15:46:35 UTC  CROP  P11 P11_c01.jpg scan_box=342,1274,509,1374 size=700x419
2026-12-03 15:46:36 UTC  CROP  P12 P12_c01.jpg scan_box=648,1200,999,1327 size=700x253
2026-12-03 15:46:36 UTC  CROP  P13 P13_c01.jpg scan_box=1064,1264,1237,1366 size=700x413
2026-12-03 15:46:36 UTC  CROP  P14 P14_c01.jpg scan_box=281,1464,453,1560 size=700x391 on=M01
2026-12-03 15:46:37 UTC  CROP  P15 P15_c01.jpg scan_box=1265,1493,1546,1627 size=700x334
2026-12-03 15:46:37 UTC  CROP  P16 P16_c01.jpg scan_box=1356,2114,1480,2187 size=700x412
2026-12-03 15:46:37 UTC  CROP  P18 P18_c01.jpg scan_box=21,1474,402,1880 size=657x700
2026-12-03 15:46:38 UTC  CROP  P18 P18_c02.jpg scan_box=486,952,942,1266 size=700x482 on=G02
2026-12-03 15:47:29 UTC  CROP  P09 P09_c02.jpg scan_box=468,1013,947,1175 size=700x237
2026-12-03 15:47:29 UTC  CROP  P06 P06_c01.jpg scan_box=292,603,421,716 size=700x613
2026-12-03 15:48:52 UTC  READINGS  places=13 letters=13 seen_sha256=7a0b4d2988a4004814f2cf68903a7c26409051a37cbeb7a7b70511279b777a36
2026-12-03 15:51:26 UTC  CROP  X01 X01_c01.jpg scan_box=1252,1542,1424,1625 size=700x338 on=G03
2026-12-03 15:53:09 UTC  APPLY  places=13 changed=11 page_sha256=798835bba2dcc36326cf96c6043b4777d7fa922fde543b1182e3e0fc5d4f369b answers_sha256=8ca28b045b44e23872e885250e64b3742ec0bea0bc2887f0a8177c509d39fc23 unknown_commands=0
2026-12-03 15:53:09 UTC  DONE  all conditions hold
2026-12-03 16:04:57 UTC  DONE  all conditions hold
```
