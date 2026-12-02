# How the run worked: Q130_03_130_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_03_130_017

Page: cote 130, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:21:58 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=28
2026-12-02 12:23:19 UTC  CROP  P01 P01_c01.jpg scan_box=1003,167,1163,249 size=700x359
2026-12-02 12:23:19 UTC  CROP  P02 P02_c01.jpg scan_box=993,436,1194,535 size=700x345
2026-12-02 12:23:19 UTC  CROP  P03 P03_c01.jpg scan_box=201,592,336,672 size=700x415
2026-12-02 12:23:19 UTC  CROP  P04 P04_c01.jpg scan_box=1159,704,1457,779 size=700x176
2026-12-02 12:23:20 UTC  CROP  P05 P05_c01.jpg scan_box=235,892,329,1064 size=383x700 on=G03
2026-12-02 12:23:20 UTC  CROP  P08 P08_c01.jpg scan_box=607,987,1090,1071 size=700x122
2026-12-02 12:23:20 UTC  CROP  P09 P09_c01.jpg scan_box=671,1094,844,1165 size=700x287
2026-12-02 12:23:20 UTC  CROP  P10 P10_c01.jpg scan_box=1081,1087,1621,1174 size=700x113
2026-12-02 12:23:20 UTC  CROP  P13 P13_c01.jpg scan_box=366,1268,516,1335 size=700x313
2026-12-02 12:23:21 UTC  CROP  P14 P14_c01.jpg scan_box=911,1255,1078,1340 size=700x356
2026-12-02 12:23:21 UTC  CROP  P15 P15_c01.jpg scan_box=737,1338,856,1413 size=700x441
2026-12-02 12:23:56 UTC  CROP  P16 P16_c01.jpg scan_box=219,1453,323,1547 size=700x633
2026-12-02 12:23:57 UTC  CROP  P18 P18_c01.jpg scan_box=688,1421,812,1468 size=700x265
2026-12-02 12:23:57 UTC  CROP  P20 P20_c01.jpg scan_box=1046,1398,1369,1506 size=700x234
2026-12-02 12:23:57 UTC  CROP  P21 P21_c01.jpg scan_box=1224,1536,1525,1625 size=700x207
2026-12-02 12:23:57 UTC  CROP  P22 P22_c01.jpg scan_box=958,1651,1062,1718 size=700x451
2026-12-02 12:23:58 UTC  CROP  P23 P23_c01.jpg scan_box=949,1781,1060,1844 size=700x397
2026-12-02 12:23:58 UTC  CROP  P25 P25_c01.jpg scan_box=652,1878,848,1952 size=700x264
2026-12-02 12:23:58 UTC  CROP  P27 P27_c01.jpg scan_box=994,1934,1371,2029 size=700x176
2026-12-02 12:23:58 UTC  CROP  P28 P28_c01.jpg scan_box=1341,1877,1666,2099 size=700x478 on=page.jpg
2026-12-02 12:23:59 UTC  CROP  P29 P29_c01.jpg scan_box=34,7,240,301 size=490x700 on=page.jpg
2026-12-02 12:24:34 UTC  READINGS  places=21 letters=41 seen_sha256=c6b06a8ce4c47bc279aafd3a1f44f5a5d876a53373fda5b569d16ac87fd648b2
2026-12-02 12:25:31 UTC  CROP  P02 P02_c02.jpg scan_box=580,441,758,530 size=700x350
2026-12-02 12:25:32 UTC  CROP  P25 P25_c02.jpg scan_box=532,1876,696,1957 size=700x346
2026-12-02 12:26:31 UTC  APPLY  places=21 changed=4 page_sha256=38a5ee2ebf6fbf1ca2df2e24ade994b20d02180ce9b654552231b7cccd590429 answers_sha256=8b1e1d5c4c0b3e7a660536917d42d1497e99bbed28efea36d3eeb8755eefee75 unknown_commands=0
2026-12-02 12:26:31 UTC  DONE  all conditions hold
2026-12-02 12:52:11 UTC  DONE  all conditions hold
```
