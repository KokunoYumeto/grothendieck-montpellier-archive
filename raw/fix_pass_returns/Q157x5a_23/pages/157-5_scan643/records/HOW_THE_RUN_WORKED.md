# How the run worked: Q157x5a_23_157-5_643

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_23_157-5_643

Page: cote 157-5, scan 643. Written by tools/done.py from out/progress.log, 2026-12-03 18:50:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:41:15 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=18
2026-12-03 18:41:46 UTC  CROP  P01 P01_c01.jpg scan_box=759,189,880,265 size=700x440
2026-12-03 18:41:46 UTC  CROP  P02 P02_c01.jpg scan_box=526,351,695,434 size=700x344
2026-12-03 18:41:46 UTC  CROP  P05 P05_c01.jpg scan_box=1387,716,1569,788 size=700x277
2026-12-03 18:41:47 UTC  CROP  P08 P08_c01.jpg scan_box=939,1009,1039,1068 size=700x413
2026-12-03 18:41:47 UTC  CROP  P08 P08_c02.jpg scan_box=562,1013,664,1101 size=700x604
2026-12-03 18:41:47 UTC  CROP  P10 P10_c01.jpg scan_box=1058,1181,1333,1264 size=700x211
2026-12-03 18:41:47 UTC  CROP  P10 P10_c02.jpg scan_box=1365,1177,1569,1254 size=700x264
2026-12-03 18:41:47 UTC  CROP  P14 P14_c01.jpg scan_box=1276,1888,1650,2008 size=700x225
2026-12-03 18:41:47 UTC  CROP  X01 X01_c01.jpg scan_box=659,2042,741,2090 size=700x410 on=G05
2026-12-03 18:42:47 UTC  READINGS  places=6 letters=6 seen_sha256=0c6229b7b4dcf67569ff86405ae22f8cc738f2b79e0591a28d1238bebefbf51a
2026-12-03 18:44:15 UTC  CROP  P19 P19_c01.jpg scan_box=15,1351,152,1486 size=700x690 on=M01
2026-12-03 18:44:45 UTC  APPLY  places=6 changed=6 page_sha256=2385e472a4b5742ecdb247fb8aa6924c7cd539682b6959dd6b77ac6895d8713f answers_sha256=729ca8dc794fce2de3396006dae6c3360dd7a74f9f54ef4f9c6b96518ac381a5 unknown_commands=0
2026-12-03 18:44:45 UTC  DONE  all conditions hold
2026-12-03 18:50:24 UTC  DONE  all conditions hold
```
