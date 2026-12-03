# How the run worked: Q157x5_70_157-5_352

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_70_157-5_352

Page: cote 157-5, scan 352. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:20 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=18
2026-12-03 15:40:26 UTC  CROP  P02 P02_c01.jpg scan_box=1027,201,1130,303 size=700x693
2026-12-03 15:40:26 UTC  CROP  P03 P03_c01.jpg scan_box=385,440,784,588 size=700x260
2026-12-03 15:40:26 UTC  CROP  P04 P04_c01.jpg scan_box=1303,498,1472,602 size=700x431
2026-12-03 15:40:27 UTC  CROP  P05 P05_c01.jpg scan_box=310,708,899,871 size=700x194
2026-12-03 15:40:27 UTC  CROP  P06 P06_c01.jpg scan_box=239,852,544,964 size=700x257
2026-12-03 15:40:27 UTC  CROP  P07 P07_c01.jpg scan_box=230,942,626,1072 size=700x230
2026-12-03 15:40:27 UTC  CROP  P12 P12_c01.jpg scan_box=992,1363,1461,1479 size=700x173
2026-12-03 15:40:28 UTC  CROP  P13 P13_c01.jpg scan_box=479,1516,860,1649 size=700x244
2026-12-03 15:40:28 UTC  CROP  P16 P16_c01.jpg scan_box=1151,1830,1373,1925 size=700x300
2026-12-03 15:40:28 UTC  CROP  P17 P17_c01.jpg scan_box=795,2115,985,2195 size=700x295
2026-12-03 15:40:28 UTC  CROP  P18 P18_c01.jpg scan_box=805,2195,900,2299 size=639x700
2026-12-03 15:40:29 UTC  CROP  P19 P19_c01.jpg scan_box=15,1939,535,2290 size=700x473 on=page.jpg
2026-12-03 15:41:48 UTC  CROP  P19 P19_c02.jpg scan_box=155,1835,519,2163 size=700x631 on=page.jpg
2026-12-03 15:42:12 UTC  READINGS  places=12 letters=12 seen_sha256=8377e67f591a267b8d28e0c2dc9fd8d2187c62db43c75e6b9b28e9c61ecf3b44
2026-12-03 15:43:56 UTC  CROP  P13 P13_c02.jpg scan_box=246,1520,476,1656 size=700x414
2026-12-03 15:45:13 UTC  APPLY  places=12 changed=10 page_sha256=b363011896a1f316424a04f02ebc585d1c8f55953175232606d4a17cb3291615 answers_sha256=f76bd6156c886d96f2da3d3e2a2e92d0aa6c8d0cd88a4d0f89dd0c4fb53c31f2 unknown_commands=0
2026-12-03 15:45:13 UTC  DONE  all conditions hold
2026-12-03 15:58:29 UTC  APPLY  places=12 changed=10 page_sha256=bf02580755b731a7aba1d937ece15e198a9fb685846a1c6b94d70948df476542 answers_sha256=7f7b27ed75822e47aefbe933e176a751252afe7ad9b29700aae164193539a409 unknown_commands=0
2026-12-03 15:58:29 UTC  DONE  all conditions hold
```
