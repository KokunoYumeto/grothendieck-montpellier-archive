# How the run worked: Q157x5_13_157-5_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_13_157-5_069

Page: cote 157-5, scan 69. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:09 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=30
2026-12-03 15:59:45 UTC  CROP  P01 P01_c01.jpg scan_box=247,75,512,180 size=700x277
2026-12-03 15:59:45 UTC  CROP  P04 P04_c01.jpg scan_box=512,126,693,215 size=700x344
2026-12-03 15:59:45 UTC  CROP  P15 P15_c01.jpg scan_box=480,815,706,926 size=700x344
2026-12-03 15:59:45 UTC  CROP  P17 P17_c01.jpg scan_box=257,924,389,1064 size=660x700
2026-12-03 15:59:46 UTC  CROP  P20 P20_c01.jpg scan_box=1387,1072,1592,1211 size=700x475
2026-12-03 15:59:46 UTC  CROP  P22 P22_c01.jpg scan_box=1392,1180,1529,1263 size=700x424
2026-12-03 15:59:46 UTC  CROP  P23 P23_c01.jpg scan_box=1542,1184,1673,1286 size=700x545
2026-12-03 15:59:46 UTC  CROP  P25 P25_c01.jpg scan_box=1213,1456,1402,1573 size=700x433
2026-12-03 15:59:47 UTC  CROP  P26 P26_c01.jpg scan_box=541,1581,821,1697 size=700x290
2026-12-03 15:59:47 UTC  CROP  P26 P26_c02.jpg scan_box=821,1547,963,1656 size=700x537
2026-12-03 15:59:47 UTC  CROP  P26 P26_c03.jpg scan_box=982,1570,1370,1661 size=700x164
2026-12-03 15:59:47 UTC  CROP  P27 P27_c01.jpg scan_box=303,1823,520,1910 size=700x281
2026-12-03 15:59:47 UTC  CROP  P28 P28_c01.jpg scan_box=986,1791,1121,1860 size=700x358
2026-12-03 15:59:48 UTC  CROP  P29 P29_c01.jpg scan_box=1241,2057,1371,2143 size=700x463
2026-12-03 16:02:14 UTC  READINGS  places=12 letters=12 seen_sha256=c622720e921796652bca4bd1e53ff4635098c86a51eac6881d4dfe3c78705ac8
2026-12-03 16:03:38 UTC  CROP  P26 P26_c04.jpg scan_box=577,1599,673,1671 size=700x525
2026-12-03 16:06:00 UTC  APPLY  places=12 changed=10 page_sha256=4ba61d66dea8afc4c42988952df4d36f794cb09d16188207016f9422ad859bf1 answers_sha256=8414dbd1ed41cc8fbb2504b6918b4aff4391bac6045619d924253136526b919b unknown_commands=0
2026-12-03 16:06:00 UTC  DONE  all conditions hold
2026-12-03 16:06:30 UTC  DONE  all conditions hold
```
