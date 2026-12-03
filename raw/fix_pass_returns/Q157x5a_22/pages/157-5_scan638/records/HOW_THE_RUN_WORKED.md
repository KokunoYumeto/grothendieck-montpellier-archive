# How the run worked: Q157x5a_22_157-5_638

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_22_157-5_638

Page: cote 157-5, scan 638. Written by tools/done.py from out/progress.log, 2026-12-03 16:23:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:59:07 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=16
2026-12-03 16:00:00 UTC  CROP  P03 P03_c01.jpg scan_box=1405,354,1629,441 size=700x272
2026-12-03 16:00:00 UTC  CROP  P07 P07_c01.jpg scan_box=676,1083,837,1153 size=700x304
2026-12-03 16:00:01 UTC  CROP  P08 P08_c01.jpg scan_box=1361,1057,1512,1131 size=700x343
2026-12-03 16:00:01 UTC  CROP  P09 P09_c01.jpg scan_box=823,1318,1117,1424 size=700x252
2026-12-03 16:00:01 UTC  CROP  P09 P09_c02.jpg scan_box=1068,1484,1264,1590 size=700x379
2026-12-03 16:00:01 UTC  CROP  P11 P11_c01.jpg scan_box=1169,1874,1557,1952 size=700x141
2026-12-03 16:00:02 UTC  CROP  P12 P12_c01.jpg scan_box=758,1915,1378,2032 size=700x132
2026-12-03 16:00:02 UTC  CROP  P14 P14_c01.jpg scan_box=539,2216,688,2298 size=700x385
2026-12-03 16:00:02 UTC  CROP  P15 P15_c01.jpg scan_box=858,2185,972,2278 size=700x571
2026-12-03 16:00:02 UTC  CROP  P16 P16_c01.jpg scan_box=1324,2145,1567,2287 size=700x409
2026-12-03 16:00:02 UTC  CROP  P17 P17_c01.jpg scan_box=215,1558,407,1706 size=700x540
2026-12-03 16:01:44 UTC  READINGS  places=10 letters=10 seen_sha256=da8dab26f217e2d7000840e3fa6ffea75314b949eda688a0c9673b97bdfe2561
2026-12-03 16:03:50 UTC  APPLY  places=10 changed=6 page_sha256=63788ee669c603fae99b972d5bd9ac7f896aeba7f0f2d2ee7f283c9af761adf2 answers_sha256=372833b7d57110a1b6d801b1b5c3c876cc276a24e0439efa9514b9fcafb9ca9f unknown_commands=0
2026-12-03 16:03:50 UTC  DONE  all conditions hold
2026-12-03 16:23:14 UTC  DONE  all conditions hold
```
