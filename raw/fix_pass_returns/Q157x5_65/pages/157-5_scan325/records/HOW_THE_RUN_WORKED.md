# How the run worked: Q157x5_65_157-5_325

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_65_157-5_325

Page: cote 157-5, scan 325. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:59 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=47
2026-12-03 15:23:36 UTC  CROP  P01 P01_c01.jpg scan_box=565,101,824,160 size=700x159
2026-12-03 15:23:37 UTC  CROP  P02 P02_c01.jpg scan_box=859,18,1211,81 size=700x125
2026-12-03 15:23:37 UTC  CROP  P04 P04_c01.jpg scan_box=367,151,798,237 size=700x140
2026-12-03 15:23:37 UTC  CROP  P04 P04_c02.jpg scan_box=207,260,836,407 size=700x164
2026-12-03 15:23:38 UTC  CROP  P07 P07_c01.jpg scan_box=1133,298,1404,370 size=700x186
2026-12-03 15:23:39 UTC  CROP  P10 P10_c01.jpg scan_box=1298,429,1423,527 size=700x549
2026-12-03 15:23:39 UTC  CROP  P12 P12_c01.jpg scan_box=1014,520,1074,580 size=700x700
2026-12-03 15:23:39 UTC  CROP  P14 P14_c01.jpg scan_box=1376,568,1657,662 size=700x234
2026-12-03 15:23:39 UTC  CROP  P18 P18_c01.jpg scan_box=1217,657,1384,729 size=700x302
2026-12-03 15:23:40 UTC  CROP  P19 P19_c01.jpg scan_box=497,762,813,833 size=700x157
2026-12-03 15:23:40 UTC  CROP  P20 P20_c01.jpg scan_box=605,841,829,968 size=700x397
2026-12-03 15:23:40 UTC  CROP  P22 P22_c01.jpg scan_box=438,1115,532,1196 size=700x603
2026-12-03 15:23:41 UTC  CROP  P26 P26_c01.jpg scan_box=241,1369,513,1464 size=700x244
2026-12-03 15:23:41 UTC  CROP  P28 P28_c01.jpg scan_box=900,1345,1117,1421 size=700x245
2026-12-03 15:23:41 UTC  CROP  P31 P31_c01.jpg scan_box=931,1410,1628,1504 size=700x94
2026-12-03 15:23:42 UTC  CROP  P35 P35_c01.jpg scan_box=271,1788,752,1885 size=700x141
2026-12-03 15:23:42 UTC  CROP  P36 P36_c01.jpg scan_box=1299,1695,1473,1803 size=700x434
2026-12-03 15:23:42 UTC  CROP  P41 P41_c01.jpg scan_box=235,2133,517,2240 size=700x266
2026-12-03 15:23:42 UTC  CROP  P43 P43_c01.jpg scan_box=1342,2125,1505,2196 size=700x305 on=G06
2026-12-03 15:23:43 UTC  CROP  P45 P45_c01.jpg scan_box=536,2269,590,2343 size=511x700
2026-12-03 15:24:32 UTC  CROP  P35 P35_c02.jpg scan_box=153,1907,522,2074 size=700x317
2026-12-03 15:24:33 UTC  CROP  P20 P20_c02.jpg scan_box=856,830,1326,913 size=700x124
2026-12-03 15:25:16 UTC  READINGS  places=19 letters=19 seen_sha256=03d35a16bec08d1706196cfa68523d989417253ac520f026b9e7f652b0711552
2026-12-03 15:26:59 UTC  CROP  P10 P10_c02.jpg scan_box=1121,433,1246,519 size=700x482
2026-12-03 15:26:59 UTC  CROP  P04 P04_c03.jpg scan_box=337,266,456,345 size=700x465
2026-12-03 15:28:42 UTC  APPLY  places=19 changed=17 page_sha256=c5d8acea36ff46bea8e4244aabc8849ea16c987520efacbcae2c5aec94385b47 answers_sha256=03487cc70d35412056691c1b8903ae60d8af75920b1b393ca76697877f2d4c0c unknown_commands=0
2026-12-03 15:28:42 UTC  DONE  all conditions hold
```
