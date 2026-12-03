# How the run worked: Q64_29_64_103

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_29_64_103

Page: cote 64, scan 103. Written by tools/done.py from out/progress.log, 2026-12-03 17:49:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:44:26 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=11
2026-12-03 17:45:40 UTC  CROP  P01 P01_c01.jpg scan_box=523,75,638,179 size=700x633
2026-12-03 17:45:40 UTC  CROP  P02 P02_c01.jpg scan_box=1078,276,1237,521 size=454x700
2026-12-03 17:45:41 UTC  CROP  P02 P02_c02.jpg scan_box=600,282,801,514 size=606x700
2026-12-03 17:45:42 UTC  CROP  P04 P04_c01.jpg scan_box=858,665,1099,734 size=700x200 on=G03
2026-12-03 17:45:43 UTC  CROP  P06 P06_c01.jpg scan_box=1256,1186,1487,1450 size=612x700
2026-12-03 17:45:43 UTC  CROP  P06 P06_c02.jpg scan_box=579,1211,1098,1478 size=700x360
2026-12-03 17:45:44 UTC  CROP  P08 P08_c01.jpg scan_box=985,1647,1255,1789 size=700x368
2026-12-03 17:45:44 UTC  CROP  P08 P08_c02.jpg scan_box=1285,1669,1594,1786 size=700x265
2026-12-03 17:45:45 UTC  CROP  P09 P09_c01.jpg scan_box=636,1949,849,2059 size=700x362
2026-12-03 17:45:46 UTC  CROP  P10 P10_c01.jpg scan_box=602,2045,738,2172 size=700x654
2026-12-03 17:45:46 UTC  CROP  P10 P10_c02.jpg scan_box=764,2032,953,2165 size=700x493
2026-12-03 17:45:47 UTC  CROP  P11 P11_c01.jpg scan_box=454,2197,681,2320 size=700x379
2026-12-03 17:45:48 UTC  CROP  P11 P11_c02.jpg scan_box=831,2190,1118,2298 size=700x263
2026-12-03 17:47:15 UTC  CROP  P06 P06_c03.jpg scan_box=891,1212,989,1293 size=700x579
2026-12-03 17:47:15 UTC  CROP  P07 P07_c01.jpg scan_box=1393,1509,1658,1581 size=700x190
2026-12-03 17:47:57 UTC  READINGS  places=8 letters=16 seen_sha256=2b49df1d7b0b92d6207314b4e61ea69af4b9e1a96b1bd6ba240daa686a168b5b
2026-12-03 17:49:38 UTC  APPLY  places=8 changed=6 page_sha256=bfdd53aba78ec58ad098b4bb092739e31748e8b25dbee1a60470386621424950 answers_sha256=2aeb673e4ecd9d9510ff21b6a96c80a866699eecc125388a513f2011d9853315 unknown_commands=0
2026-12-03 17:49:39 UTC  DONE  all conditions hold
```
