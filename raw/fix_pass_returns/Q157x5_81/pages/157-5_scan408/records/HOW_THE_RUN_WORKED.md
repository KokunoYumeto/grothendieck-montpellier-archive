# How the run worked: Q157x5_81_157-5_408

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_81_157-5_408

Page: cote 157-5, scan 408. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:01 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=29
2026-12-03 15:42:10 UTC  CROP  P01 P01_c01.jpg scan_box=848,64,1039,180 size=700x425
2026-12-03 15:42:10 UTC  CROP  P05 P05_c01.jpg scan_box=553,536,726,681 size=700x587
2026-12-03 15:42:10 UTC  CROP  P06 P06_c01.jpg scan_box=745,580,904,704 size=700x546
2026-12-03 15:42:11 UTC  CROP  P07 P07_c01.jpg scan_box=1507,532,1642,619 size=700x451
2026-12-03 15:42:11 UTC  CROP  P08 P08_c01.jpg scan_box=216,747,540,892 size=700x313
2026-12-03 15:42:11 UTC  CROP  P10 P10_c01.jpg scan_box=240,997,367,1096 size=700x546
2026-12-03 15:42:12 UTC  CROP  P13 P13_c01.jpg scan_box=1451,816,1672,954 size=700x437
2026-12-03 15:42:12 UTC  CROP  P14 P14_c01.jpg scan_box=605,1064,891,1156 size=700x225
2026-12-03 15:42:12 UTC  CROP  P15 P15_c01.jpg scan_box=986,1111,1275,1201 size=700x218
2026-12-03 15:42:12 UTC  CROP  P16 P16_c01.jpg scan_box=1318,1071,1657,1181 size=700x227
2026-12-03 15:42:13 UTC  CROP  P18 P18_c01.jpg scan_box=398,1541,669,1660 size=700x307
2026-12-03 15:42:13 UTC  CROP  P20 P20_c01.jpg scan_box=533,1639,702,1718 size=700x327
2026-12-03 15:42:13 UTC  CROP  P23 P23_c01.jpg scan_box=1445,1608,1672,1730 size=700x376
2026-12-03 15:42:13 UTC  CROP  P24 P24_c01.jpg scan_box=1006,1746,1313,1845 size=700x226 on=G04
2026-12-03 15:42:14 UTC  CROP  P26 P26_c01.jpg scan_box=1209,1939,1312,2034 size=700x646
2026-12-03 15:42:14 UTC  CROP  P28 P28_c01.jpg scan_box=883,2191,1075,2297 size=700x386
2026-12-03 15:44:33 UTC  READINGS  places=16 letters=16 seen_sha256=9e7be1ee6974eb6cf77e35f8bd057538af1b9d26a4d1bd9663aaba6cf6c84079
2026-12-03 15:45:31 UTC  CROP  P16 P16_c02.jpg scan_box=839,1468,1021,1561 size=700x358
2026-12-03 15:45:31 UTC  CROP  P28 P28_c02.jpg scan_box=934,2242,1004,2293 size=700x510
2026-12-03 15:45:32 UTC  CROP  P28 P28_c03.jpg scan_box=1268,1226,1453,1316 size=700x341 on=G03
2026-12-03 15:48:06 UTC  APPLY  places=16 changed=15 page_sha256=6ec06693228e17011db1ce34c090420b733b7b6b824881114a7a58204512c87f answers_sha256=bf1bc789dac822552cf359077b0938520254cc49e66c7d4d33781c7d689977ad unknown_commands=0
2026-12-03 15:48:06 UTC  DONE  all conditions hold
2026-12-03 15:55:01 UTC  DONE  all conditions hold
```
