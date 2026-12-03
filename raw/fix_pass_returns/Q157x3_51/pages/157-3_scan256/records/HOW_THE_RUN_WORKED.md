# How the run worked: Q157x3_51_157-3_256

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_51_157-3_256

Page: cote 157-3, scan 256. Written by tools/done.py from out/progress.log, 2026-12-03 15:45:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:02 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=9
2026-12-03 15:40:33 UTC  CROP  P01 P01_c01.jpg scan_box=1254,56,1455,173 size=700x407
2026-12-03 15:40:34 UTC  CROP  P02 P02_c01.jpg scan_box=1395,237,1495,318 size=700x567
2026-12-03 15:40:34 UTC  CROP  P03 P03_c01.jpg scan_box=868,363,1001,434 size=700x374
2026-12-03 15:40:34 UTC  CROP  P04 P04_c01.jpg scan_box=552,685,708,787 size=700x458
2026-12-03 15:40:34 UTC  CROP  P05 P05_c01.jpg scan_box=935,1090,1001,1175 size=544x700
2026-12-03 15:40:35 UTC  CROP  P06 P06_c01.jpg scan_box=911,1303,1202,1405 size=700x245 on=G03
2026-12-03 15:40:35 UTC  CROP  P07 P07_c01.jpg scan_box=418,1457,682,1609 size=700x403
2026-12-03 15:40:35 UTC  CROP  P09 P09_c01.jpg scan_box=1460,2178,1633,2264 size=700x348
2026-12-03 15:42:07 UTC  READINGS  places=8 letters=8 seen_sha256=bc89d885837132076ed3655e6b67d0913b34ca349029267b98c7b502c1005408
2026-12-03 15:43:58 UTC  CROP  P06 P06_c02.jpg scan_box=923,1318,1012,1403 size=700x669 on=G03
2026-12-03 15:43:58 UTC  CROP  P08 P08_c01.jpg scan_box=1134,1790,1532,1918 size=700x225 on=G04
2026-12-03 15:45:19 UTC  APPLY  places=8 changed=8 page_sha256=6d1f78750d09af6769abecc5396bb56ec8f4528ca58da15af32a86d6e2f3d77e answers_sha256=ee3dc2ecad933aab42f71e528a1815c5d1b8110fe13e8d34b29534051fa887eb unknown_commands=0
2026-12-03 15:45:20 UTC  DONE  all conditions hold
2026-12-03 15:45:38 UTC  DONE  all conditions hold
```
