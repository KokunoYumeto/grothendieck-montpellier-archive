# How the run worked: N34_08_34_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_08_34_090

Page: cote 34, scan 90. Written by tools/done.py from out/progress.log, 2026-12-01 18:06:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:44:25 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=7
2026-12-01 17:45:04 UTC  CROP  P02 P02_c01.jpg scan_box=404,213,497,283 size=700x527
2026-12-01 17:45:04 UTC  CROP  P18 P18_c01.jpg scan_box=1052,1191,1446,1258 size=700x119
2026-12-01 17:45:04 UTC  CROP  P18 P18_c02.jpg scan_box=1444,1182,1661,1252 size=700x226
2026-12-01 17:45:05 UTC  CROP  P20 P20_c01.jpg scan_box=392,1453,557,1540 size=700x369
2026-12-01 17:45:05 UTC  CROP  P20 P20_c02.jpg scan_box=545,1444,921,1529 size=700x158
2026-12-01 17:45:05 UTC  CROP  P20 P20_c03.jpg scan_box=921,1410,1217,1513 size=700x244
2026-12-01 17:45:06 UTC  CROP  P26 P26_c01.jpg scan_box=744,1889,950,1960 size=700x241
2026-12-01 17:45:06 UTC  CROP  P26 P26_c02.jpg scan_box=972,1873,1180,1945 size=700x242
2026-12-01 17:45:07 UTC  CROP  P26 P26_c03.jpg scan_box=1178,1855,1420,1951 size=700x278
2026-12-01 17:45:08 UTC  CROP  P27 P27_c01.jpg scan_box=764,1982,1081,2095 size=700x250
2026-12-01 17:45:08 UTC  CROP  P27 P27_c02.jpg scan_box=1126,1978,1386,2074 size=700x258
2026-12-01 17:45:09 UTC  CROP  P27 P27_c03.jpg scan_box=1390,1968,1578,2068 size=700x372
2026-12-01 17:45:09 UTC  CROP  P28 P28_c01.jpg scan_box=7,2061,134,2157 size=700x529 on=page.jpg
2026-12-01 17:45:32 UTC  READINGS  places=7 letters=12 seen_sha256=ee2cfb56fc4c67e79d600aa1c8806f2ba795f8ed4dfc83dbb8d70aa2061d01f5
2026-12-01 17:46:28 UTC  APPLY  places=7 changed=2 page_sha256=87e4d3e002c1177d2fd003c32838808464578afc42cf8ce039e16a071cb01dec answers_sha256=27b9857f1f1331f9aab84f78f0efaddbbaba737affb1a4236d65391711080fac unknown_commands=0
2026-12-01 17:46:29 UTC  DONE  all conditions hold
2026-12-01 18:06:58 UTC  DONE  all conditions hold
```
