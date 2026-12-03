# How the run worked: Q157x5_11_157-5_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_11_157-5_057

Page: cote 157-5, scan 57. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:01 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=18
2026-12-03 15:51:20 UTC  CROP  P01 P01_c01.jpg scan_box=651,28,743,89 size=700x464
2026-12-03 15:51:21 UTC  CROP  P03 P03_c01.jpg scan_box=1235,325,1440,419 size=700x321
2026-12-03 15:51:21 UTC  CROP  P05 P05_c01.jpg scan_box=235,535,422,660 size=700x468
2026-12-03 15:51:21 UTC  CROP  P06 P06_c01.jpg scan_box=1139,446,1246,585 size=539x700
2026-12-03 15:51:21 UTC  CROP  P07 P07_c01.jpg scan_box=1266,449,1537,556 size=700x276
2026-12-03 15:51:22 UTC  CROP  P08 P08_c01.jpg scan_box=593,852,1233,1030 size=700x195
2026-12-03 15:51:22 UTC  CROP  P09 P09_c01.jpg scan_box=1087,948,1355,1073 size=700x326
2026-12-03 15:51:22 UTC  CROP  P11 P11_c01.jpg scan_box=305,1277,446,1381 size=700x516
2026-12-03 15:51:23 UTC  CROP  P12 P12_c01.jpg scan_box=1221,1154,1366,1230 size=700x367
2026-12-03 15:51:23 UTC  CROP  P13 P13_c01.jpg scan_box=1268,1477,1635,1563 size=700x164
2026-12-03 15:51:23 UTC  CROP  P15 P15_c01.jpg scan_box=329,2090,439,2201 size=694x700
2026-12-03 15:51:23 UTC  CROP  P17 P17_c01.jpg scan_box=304,2195,428,2271 size=700x429
2026-12-03 15:51:24 UTC  CROP  P18 P18_c01.jpg scan_box=731,2230,1157,2341 size=700x182
2026-12-03 15:51:24 UTC  CROP  P19 P19_c01.jpg scan_box=24,1842,584,2328 size=700x608 on=G04
2026-12-03 15:53:18 UTC  CROP  P19 P19_c02.jpg scan_box=24,1995,365,2334 size=700x696 on=G04
2026-12-03 15:53:19 UTC  CROP  P19 P19_c03.jpg scan_box=244,1777,597,2153 size=657x700 on=G04
2026-12-03 15:53:19 UTC  CROP  P11 P11_c02.jpg scan_box=289,1284,410,1377 size=700x538
2026-12-03 15:54:22 UTC  CROP  P19 P19_c04.jpg scan_box=263,2067,443,2232 size=700x642 on=G04
2026-12-03 15:55:20 UTC  READINGS  places=14 letters=14 seen_sha256=ea8038a6b0cb05989ab9915e4caab238602f7223cc342646398c112062ba97b7
2026-12-03 15:57:25 UTC  CROP-REFUSED  P08 used=18 cap=18
2026-12-03 15:59:17 UTC  APPLY  places=14 changed=11 page_sha256=6ad87d54a216d33f35dd3d9e580cd30bef79d6b0d9a068f7cd152207011faf0f answers_sha256=8f0cbcbc6703b8308541b069ddf8a359f1ed3d8819e1a07e78eec800e00e550e unknown_commands=0
2026-12-03 15:59:17 UTC  DONE  all conditions hold
```
