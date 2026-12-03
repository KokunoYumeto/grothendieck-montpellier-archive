# How the run worked: Q157x5_57_157-5_286

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_57_157-5_286

Page: cote 157-5, scan 286. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:01 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=27
2026-12-03 15:39:50 UTC  CROP  P01 P01_c01.jpg scan_box=791,154,1053,286 size=700x353
2026-12-03 15:39:51 UTC  CROP  P01 P01_c02.jpg scan_box=1321,172,1650,277 size=700x223
2026-12-03 15:39:51 UTC  CROP  P04 P04_c01.jpg scan_box=258,440,428,518 size=700x321
2026-12-03 15:39:51 UTC  CROP  P08 P08_c01.jpg scan_box=891,709,1041,819 size=700x513
2026-12-03 15:39:52 UTC  CROP  P09 P09_c01.jpg scan_box=898,865,1243,974 size=700x221
2026-12-03 15:39:52 UTC  CROP  P10 P10_c01.jpg scan_box=1309,846,1621,952 size=700x238
2026-12-03 15:39:52 UTC  CROP  P12 P12_c01.jpg scan_box=698,1074,982,1177 size=700x254
2026-12-03 15:39:52 UTC  CROP  P18 P18_c01.jpg scan_box=1260,1225,1428,1315 size=700x375
2026-12-03 15:39:53 UTC  CROP  P19 P19_c01.jpg scan_box=813,1363,917,1442 size=700x532
2026-12-03 15:39:53 UTC  CROP  P22 P22_c01.jpg scan_box=393,1895,896,2041 size=700x203
2026-12-03 15:39:54 UTC  CROP  P24 P24_c01.jpg scan_box=414,2094,725,2202 size=700x243
2026-12-03 15:39:54 UTC  CROP  P26 P26_c01.jpg scan_box=1241,2003,1586,2109 size=700x215
2026-12-03 15:39:55 UTC  CROP  P27 P27_c01.jpg scan_box=1387,2086,1655,2187 size=700x264
2026-12-03 15:39:55 UTC  CROP  P28 P28_c01.jpg scan_box=25,2088,521,2337 size=700x351 on=G03
2026-12-03 15:41:16 UTC  READINGS  places=13 letters=13 seen_sha256=fef90869572c25a7c0782bba3a920494f88bb389325e2d925c3e782e0074e492
2026-12-03 15:42:41 UTC  CROP  P01 P01_c03.jpg scan_box=580,194,721,291 size=700x482
2026-12-03 15:42:41 UTC  CROP  P28 P28_c02.jpg scan_box=154,2177,451,2339 size=700x382 on=G03
2026-12-03 15:43:52 UTC  APPLY  places=13 changed=9 page_sha256=6e1f374b35bca50c20a5984a0b459add50057eb880264b714338fad267372467 answers_sha256=1c1bb6a85641918cd34df0a575a6a210dba9f62e96c4dcda90fe8f973d7affc3 unknown_commands=0
2026-12-03 15:43:52 UTC  DONE  all conditions hold
2026-12-03 16:02:18 UTC  DONE  all conditions hold
```
