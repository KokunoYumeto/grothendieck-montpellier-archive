# How the run worked: Q45_04_45_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_04_45_022

Page: cote 45, scan 22. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:00 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=18
2026-12-03 15:23:00 UTC  CROP  P01 P01_c01.jpg scan_box=252,24,518,133 size=700x287
2026-12-03 15:23:01 UTC  CROP  P02 P02_c01.jpg scan_box=1016,67,1246,150 size=700x253
2026-12-03 15:23:01 UTC  CROP  P03 P03_c01.jpg scan_box=1107,145,1318,229 size=700x279
2026-12-03 15:23:02 UTC  CROP  P04 P04_c01.jpg scan_box=836,319,1173,395 size=700x158
2026-12-03 15:23:02 UTC  CROP  P05 P05_c01.jpg scan_box=554,592,1021,712 size=700x180
2026-12-03 15:23:03 UTC  CROP  P05 P05_c02.jpg scan_box=1278,402,1646,558 size=700x297
2026-12-03 15:23:03 UTC  CROP  P06 P06_c01.jpg scan_box=867,994,1331,1098 size=700x157
2026-12-03 15:23:04 UTC  CROP  P07 P07_c01.jpg scan_box=1395,996,1576,1091 size=700x367
2026-12-03 15:23:04 UTC  CROP  P08 P08_c01.jpg scan_box=562,1100,704,1211 size=700x547
2026-12-03 15:23:04 UTC  CROP  P09 P09_c01.jpg scan_box=1006,1078,1554,1200 size=700x156
2026-12-03 15:23:04 UTC  CROP  P10 P10_c01.jpg scan_box=732,1230,923,1344 size=700x418
2026-12-03 15:23:05 UTC  CROP  P11 P11_c01.jpg scan_box=1138,1228,1563,1333 size=700x173
2026-12-03 15:23:05 UTC  CROP  P12 P12_c01.jpg scan_box=700,1410,911,1517 size=700x355
2026-12-03 15:23:05 UTC  CROP  P12 P12_c02.jpg scan_box=913,1412,1090,1518 size=700x419
2026-12-03 15:23:06 UTC  CROP  P13 P13_c01.jpg scan_box=688,1515,1391,1620 size=700x105
2026-12-03 15:23:06 UTC  CROP  P15 P15_c01.jpg scan_box=545,1752,640,1819 size=700x494
2026-12-03 15:23:06 UTC  CROP  P16 P16_c01.jpg scan_box=1027,1711,1299,1811 size=700x257
2026-12-03 15:23:07 UTC  CROP  P17 P17_c01.jpg scan_box=427,1823,717,1916 size=700x224
2026-12-03 15:24:51 UTC  READINGS  places=16 letters=31 seen_sha256=65fee5f561da7a16c42fde72cc334b31c3cbbbe62bbd984e9671fae880993441
2026-12-03 15:26:11 UTC  CROP  P09 P09_c02.jpg scan_box=415,1237,733,1344 size=700x236
2026-12-03 15:28:01 UTC  APPLY  places=16 changed=12 page_sha256=23d31ea589c3779274e445125ac67a1f1e613446c35f484e340701122ea2b100 answers_sha256=9c8f42e091c78093012b5fd15246946d15f43d6d36ae87f0da89dfc9319ff365 unknown_commands=0
2026-12-03 15:28:01 UTC  DONE  all conditions hold
```
