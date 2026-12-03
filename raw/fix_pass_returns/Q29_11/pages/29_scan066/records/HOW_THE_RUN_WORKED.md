# How the run worked: Q29_11_29_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_11_29_066

Page: cote 29, scan 66. Written by tools/done.py from out/progress.log, 2026-12-03 15:08:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:03:19 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=29
2026-12-03 15:04:30 UTC  CROP  P01 P01_c01.jpg scan_box=1403,92,1592,184 size=700x341
2026-12-03 15:04:30 UTC  CROP  P04 P04_c01.jpg scan_box=1182,250,1442,328 size=700x210
2026-12-03 15:04:30 UTC  CROP  P05 P05_c01.jpg scan_box=1468,249,1624,329 size=700x359
2026-12-03 15:04:31 UTC  CROP  P06 P06_c01.jpg scan_box=1187,337,1586,421 size=700x147
2026-12-03 15:04:31 UTC  CROP  P10 P10_c01.jpg scan_box=1381,790,1623,878 size=700x255
2026-12-03 15:04:31 UTC  CROP  P13 P13_c01.jpg scan_box=945,1053,1042,1141 size=700x635
2026-12-03 15:04:31 UTC  CROP  P15 P15_c01.jpg scan_box=879,1138,979,1222 size=700x588
2026-12-03 15:04:31 UTC  CROP  P16 P16_c01.jpg scan_box=1479,1133,1639,1197 size=700x280
2026-12-03 15:04:31 UTC  CROP  P17 P17_c01.jpg scan_box=968,1204,1291,1282 size=700x169
2026-12-03 15:04:32 UTC  CROP  P18 P18_c01.jpg scan_box=1417,1319,1608,1471 size=700x557
2026-12-03 15:04:32 UTC  CROP  P24 P24_c01.jpg scan_box=1061,1820,1176,1896 size=700x463
2026-12-03 15:04:32 UTC  CROP  P31 P31_c01.jpg scan_box=18,407,259,648 size=700x700
2026-12-03 15:04:32 UTC  CROP  P31 P31_c02.jpg scan_box=22,487,362,801 size=700x646
2026-12-03 15:05:30 UTC  CROP  P13 P13_c02.jpg scan_box=918,1054,1060,1140 size=700x424
2026-12-03 15:05:30 UTC  CROP  P31 P31_c03.jpg scan_box=171,419,360,545 size=700x467
2026-12-03 15:06:08 UTC  READINGS  places=12 letters=24 seen_sha256=658fc36cdaa8aaaf9aae9d06f371ad2af2d94f351845c56a4860ad2b570af711
2026-12-03 15:08:26 UTC  APPLY  places=12 changed=5 page_sha256=061187205f021c9b1e746173e791658d18b577329265a0533eac23b05336602b answers_sha256=0c184f61ffdf7568f8f193df7a19aa39d626d3aa9545cb00d40b89c4a59a05e6 unknown_commands=0
2026-12-03 15:08:26 UTC  DONE  all conditions hold
```
