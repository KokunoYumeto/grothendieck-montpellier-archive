# How the run worked: Q157x5_84_157-5_424

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_84_157-5_424

Page: cote 157-5, scan 424. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:18 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=22
2026-12-03 15:35:21 UTC  CROP  P02 P02_c01.jpg scan_box=638,114,970,200 size=700x181
2026-12-03 15:35:22 UTC  CROP  P03 P03_c01.jpg scan_box=264,342,487,419 size=700x242
2026-12-03 15:35:22 UTC  CROP  P06 P06_c01.jpg scan_box=494,654,633,752 size=700x494
2026-12-03 15:35:23 UTC  CROP  P07 P07_c01.jpg scan_box=906,583,1029,660 size=700x438
2026-12-03 15:35:24 UTC  CROP  P15 P15_c01.jpg scan_box=391,1196,1250,1345 size=700x121
2026-12-03 15:35:25 UTC  CROP  P16 P16_c01.jpg scan_box=986,1235,1259,1365 size=700x333
2026-12-03 15:35:26 UTC  CROP  P18 P18_c01.jpg scan_box=874,1361,1204,1457 size=700x204
2026-12-03 15:35:27 UTC  CROP  P20 P20_c01.jpg scan_box=517,1719,996,1841 size=700x178
2026-12-03 15:35:28 UTC  CROP  P20 P20_c02.jpg scan_box=946,1667,1191,1833 size=700x474
2026-12-03 15:35:29 UTC  CROP  P21 P21_c01.jpg scan_box=654,2046,908,2144 size=700x270
2026-12-03 15:35:30 UTC  CROP  P21 P21_c02.jpg scan_box=1122,1982,1394,2091 size=700x281
2026-12-03 15:35:31 UTC  CROP  P22 P22_c01.jpg scan_box=938,2187,1277,2287 size=700x206
2026-12-03 15:37:35 UTC  READINGS  places=10 letters=10 seen_sha256=acb107af8a15474e26eb6d13a0ccfb82bb75d1c3c24d9ff3f1eab8888c6e8b8a
2026-12-03 15:39:08 UTC  CROP  X01 X01_c01.jpg scan_box=1060,1095,1301,1192 size=700x282 on=G02
2026-12-03 15:41:02 UTC  CROP  X02 X02_c01.jpg scan_box=1104,1333,1227,1410 size=700x438 on=G02
2026-12-03 15:44:06 UTC  APPLY  places=10 changed=11 page_sha256=bd4863d5fc3474c4ee18026e97ba8f5785f7fd35f735b459a6f8886a68c6eed4 answers_sha256=36b3635348810946e382bd5f421095e910d7cbce61bba7970b5b22ea5287a002 unknown_commands=0
2026-12-03 15:44:06 UTC  DONE  all conditions hold
2026-12-03 15:44:28 UTC  DONE  all conditions hold
```
