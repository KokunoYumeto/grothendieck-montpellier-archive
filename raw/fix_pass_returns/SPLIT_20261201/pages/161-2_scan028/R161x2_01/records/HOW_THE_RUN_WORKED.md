# How the run worked: R161x2_01_161-2_028

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R161x2_01_161-2_028

Page: cote 161-2, scan 28. Written by tools/done.py from out/progress.log, 2026-12-01 18:15:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:43:06 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=8
2026-12-01 17:44:18 UTC  CROP  P02 P02_c01.jpg scan_box=986,173,1175,263 size=700x333
2026-12-01 17:44:19 UTC  CROP  P04 P04_c01.jpg scan_box=851,223,1023,309 size=700x350
2026-12-01 17:44:20 UTC  CROP  P05 P05_c01.jpg scan_box=695,320,985,405 size=700x205
2026-12-01 17:44:21 UTC  CROP  P07 P07_c01.jpg scan_box=200,550,322,633 size=700x476
2026-12-01 17:44:22 UTC  CROP  P08 P08_c01.jpg scan_box=598,555,803,630 size=700x256
2026-12-01 17:44:23 UTC  CROP  P17 P17_c01.jpg scan_box=1207,1013,1374,1116 size=700x432
2026-12-01 17:44:24 UTC  CROP  P18 P18_c01.jpg scan_box=1023,1218,1361,1314 size=700x199
2026-12-01 17:44:25 UTC  CROP  P22 P22_c01.jpg scan_box=672,1437,927,1530 size=700x255
2026-12-01 17:44:25 UTC  CROP  P22 P22_c02.jpg scan_box=1179,1478,1454,1541 size=700x160
2026-12-01 17:45:30 UTC  READINGS  places=8 letters=16 seen_sha256=96d1d89c0a7a1f94078ba58e889fe172cf63595c0a031d7724f335108c4ce170
2026-12-01 17:46:55 UTC  CROP  P18 P18_c02.jpg scan_box=1352,1234,1503,1311 size=700x357
2026-12-01 17:48:03 UTC  APPLY  places=8 changed=2 page_sha256=a14134b3d298bc3ef1f690796e2c0b3ae91ec0d15b99140c2ac080636d64fb52 answers_sha256=c8f4d76aa69453025986ce920d610ef31e0b6c9fc91befdeb7413d16474fa413 unknown_commands=0
2026-12-01 17:48:03 UTC  DONE  all conditions hold
2026-12-01 18:15:01 UTC  DONE  all conditions hold
```
