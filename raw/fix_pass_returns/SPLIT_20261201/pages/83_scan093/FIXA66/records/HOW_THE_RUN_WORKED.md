# How the run worked: FIXA66_83_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA66_83_093

Page: cote 83, scan 93. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 15:19:18 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=5
2026-12-01 15:19:46 UTC  CROP  P01 P01_c01.jpg scan_box=395,91,1050,255 size=700x175 on=page.jpg
2026-12-01 15:19:46 UTC  CROP  P01 P01_c02.jpg scan_box=981,115,1624,263 size=700x161 on=page.jpg
2026-12-01 15:19:46 UTC  CROP  P01 P01_c03.jpg scan_box=672,371,1016,442 size=700x144
2026-12-01 15:19:46 UTC  CROP  P01 P01_c04.jpg scan_box=1037,371,1204,440 size=700x289
2026-12-01 15:19:46 UTC  CROP  P01 P01_c05.jpg scan_box=1267,358,1554,442 size=700x205
2026-12-01 15:19:46 UTC  CROP  P01 P01_c06.jpg scan_box=646,437,953,510 size=700x166
2026-12-01 15:19:46 UTC  CROP  P01 P01_c07.jpg scan_box=1021,433,1226,513 size=700x273
2026-12-01 15:19:47 UTC  CROP  P01 P01_c08.jpg scan_box=1274,433,1557,514 size=700x200
2026-12-01 15:19:47 UTC  CROP  P02 P02_c01.jpg scan_box=481,987,903,1177 size=700x315
2026-12-01 15:19:47 UTC  CROP  P02 P02_c02.jpg scan_box=939,1033,1372,1176 size=700x231
2026-12-01 15:19:47 UTC  CROP  P02 P02_c03.jpg scan_box=649,1163,1100,1256 size=700x144
2026-12-01 15:19:47 UTC  CROP  P02 P02_c04.jpg scan_box=1105,1141,1497,1245 size=700x186
2026-12-01 15:19:47 UTC  CROP  P02 P02_c05.jpg scan_box=622,1248,1097,1387 size=700x205
2026-12-01 15:19:47 UTC  CROP  P02 P02_c06.jpg scan_box=1198,1248,1420,1342 size=700x296
2026-12-01 15:19:47 UTC  CROP  P02 P02_c07.jpg scan_box=718,1674,914,1766 size=700x329
2026-12-01 15:19:47 UTC  CROP  P02 P02_c08.jpg scan_box=1007,1758,1460,1860 size=700x158
2026-12-01 15:19:47 UTC  CROP  P02 P02_c09.jpg scan_box=1286,1874,1510,1969 size=700x297
2026-12-01 15:19:47 UTC  CROP  P03 P03_c01.jpg scan_box=516,1911,906,1977 size=700x118
2026-12-01 15:19:47 UTC  CROP  P04 P04_c01.jpg scan_box=40,2123,438,2266 size=700x252
2026-12-01 15:19:47 UTC  CROP  P05 P05_c01.jpg scan_box=607,2039,1119,2272 size=700x319
2026-12-01 15:19:47 UTC  CROP  P07 P07_c01.jpg scan_box=83,343,1520,1249 size=700x441
2026-12-01 15:20:24 UTC  READINGS  places=7 letters=14 seen_sha256=22109b2d13e344f58960f4bf207946a3dcbceb9a4b4764f544819ec2d02cb007
2026-12-01 15:21:38 UTC  APPLY  places=7 changed=5 page_sha256=c787948ae669a038736a05f873891a00229fceb08587a82fbc8b1c78a48a4f69 answers_sha256=ebe4a848cc14ce0009134d20678297d1ed4c12825ea54724c2cb48e9de3b46a9 unknown_commands=0
2026-12-01 15:21:39 UTC  DONE  all conditions hold
2026-12-01 15:43:55 UTC  DONE  all conditions hold
```
