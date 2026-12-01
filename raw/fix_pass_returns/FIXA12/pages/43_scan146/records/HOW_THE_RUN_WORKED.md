# How the run worked: FIXA12_43_146

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA12_43_146

Page: cote 43, scan 146. Written by tools/done.py from out/progress.log, 2026-12-01 11:08:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:43:54 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=0
2026-12-01 10:44:16 UTC  CROP  P01 P01_c01.jpg scan_box=149,44,443,215 size=700x407
2026-12-01 10:44:16 UTC  CROP  P01 P01_c02.jpg scan_box=515,7,881,205 size=700x379
2026-12-01 10:44:17 UTC  CROP  P01 P01_c03.jpg scan_box=777,81,1124,216 size=700x272
2026-12-01 10:44:17 UTC  CROP  P01 P01_c04.jpg scan_box=1136,72,1395,213 size=700x381 on=page.jpg
2026-12-01 10:44:31 UTC  CROP  P01 P01_c05.jpg scan_box=369,247,820,381 size=700x208 on=page.jpg
2026-12-01 10:44:31 UTC  CROP  P01 P01_c06.jpg scan_box=812,247,1186,381 size=700x251 on=page.jpg
2026-12-01 10:44:32 UTC  CROP  P01 P01_c07.jpg scan_box=399,402,1008,548 size=700x168 on=G02
2026-12-01 10:44:32 UTC  CROP  P02 P02_c01.jpg scan_box=255,587,640,743 size=700x284 on=page.jpg
2026-12-01 10:44:32 UTC  CROP  P02 P02_c02.jpg scan_box=602,583,884,740 size=700x390 on=page.jpg
2026-12-01 10:44:43 UTC  CROP  P03 P03_c01.jpg scan_box=621,831,1086,984 size=700x230 on=page.jpg
2026-12-01 10:44:44 UTC  CROP  P03 P03_c02.jpg scan_box=1078,827,1643,1029 size=700x250 on=page.jpg
2026-12-01 10:44:44 UTC  CROP  P04 P04_c01.jpg scan_box=531,1155,886,1269 size=700x225
2026-12-01 10:44:45 UTC  CROP  P04 P04_c02.jpg scan_box=837,1162,1230,1255 size=700x166
2026-12-01 10:44:45 UTC  CROP  P05 P05_c01.jpg scan_box=925,1243,1230,1363 size=700x275
2026-12-01 10:45:14 UTC  CROP  P01 P01_c08.jpg scan_box=864,94,942,177 size=658x700
2026-12-01 10:45:39 UTC  READINGS  places=5 letters=10 seen_sha256=7a9ac0195c1c1a54415bd869868968fa2e8695854409e3f548cd3a0d9767f108
2026-12-01 10:46:48 UTC  APPLY  places=5 changed=4 page_sha256=c0e8d29e6ae7dbf411f93b52ddf30e45bc757b191e7b8f58ebf126983abb6ac1 answers_sha256=592059811ed238ba8b0a48d241e34dc68e0266f7cd2753f7f39597e87fab433a unknown_commands=0
2026-12-01 10:46:58 UTC  DONE  all conditions hold
2026-12-01 11:08:06 UTC  DONE  all conditions hold
```
