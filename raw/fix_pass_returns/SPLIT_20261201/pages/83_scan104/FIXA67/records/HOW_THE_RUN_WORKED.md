# How the run worked: FIXA67_83_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA67_83_104

Page: cote 83, scan 104. Written by tools/done.py from out/progress.log, 2026-12-01 15:29:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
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
| PAGE | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:12:09 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=7
2026-12-01 15:12:24 UTC  CROP  P04 P04_c01.jpg scan_box=478,251,564,361 size=547x700
2026-12-01 15:12:24 UTC  CROP  P05 P05_c01.jpg scan_box=958,358,1145,452 size=700x352
2026-12-01 15:12:25 UTC  CROP  P05 P05_c02.jpg scan_box=1180,318,1398,393 size=700x241
2026-12-01 15:12:25 UTC  CROP  P06 P06_c01.jpg scan_box=675,600,934,703 size=700x278
2026-12-01 15:12:25 UTC  CROP  P08 P08_c01.jpg scan_box=426,976,616,1096 size=700x442
2026-12-01 15:12:25 UTC  CROP  P08 P08_c02.jpg scan_box=809,967,1123,1106 size=700x310
2026-12-01 15:12:25 UTC  CROP  P08 P08_c03.jpg scan_box=1050,1140,1268,1267 size=700x408
2026-12-01 15:12:25 UTC  CROP  P08 P08_c04.jpg scan_box=1261,1146,1483,1245 size=700x312
2026-12-01 15:12:25 UTC  CROP  P10 P10_c01.jpg scan_box=1310,1378,1473,1488 size=700x472
2026-12-01 15:12:25 UTC  CROP  P11 P11_c01.jpg scan_box=278,1688,376,1833 size=473x700
2026-12-01 15:12:25 UTC  CROP  P12 P12_c01.jpg scan_box=1083,2008,1190,2125 size=640x700
2026-12-01 15:12:40 UTC  READINGS  places=7 letters=10 seen_sha256=5af7b05808268e23b6e8a3d02d3f6c14b8cf07634bd339e669468980951a808b
2026-12-01 15:13:18 UTC  APPLY  places=7 changed=3 page_sha256=f821c0e9c67cc51e8e5b5026c58053070bf581d34b0092a141790cb9a856af65 answers_sha256=96e5a0399c1bbdf3d2eed009eedd09e8c1473ad81c41da9993e2bbe5590df59c unknown_commands=0
2026-12-01 15:13:18 UTC  DONE  all conditions hold
2026-12-01 15:29:57 UTC  DONE  all conditions hold
```
