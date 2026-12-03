# How the run worked: Q157x2_52_157-2_260

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_52_157-2_260

Page: cote 157-2, scan 260. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:27 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=18
2026-12-03 15:43:15 UTC  CROP  P01 P01_c01.jpg scan_box=256,96,511,188 size=700x253
2026-12-03 15:43:16 UTC  CROP  P03 P03_c01.jpg scan_box=729,837,1105,927 size=700x168
2026-12-03 15:43:16 UTC  CROP  P04 P04_c01.jpg scan_box=1018,907,1256,990 size=700x244
2026-12-03 15:43:16 UTC  CROP  P05 P05_c01.jpg scan_box=513,1039,610,1110 size=700x512
2026-12-03 15:43:16 UTC  CROP  P06 P06_c01.jpg scan_box=1336,974,1484,1050 size=700x359
2026-12-03 15:43:17 UTC  CROP  P07 P07_c01.jpg scan_box=215,1349,329,1427 size=700x479
2026-12-03 15:43:17 UTC  CROP  P08 P08_c01.jpg scan_box=1354,1241,1646,1340 size=700x237
2026-12-03 15:43:17 UTC  CROP  P09 P09_c01.jpg scan_box=865,1402,1047,1473 size=700x273
2026-12-03 15:43:17 UTC  CROP  P10 P10_c01.jpg scan_box=1437,1357,1592,1437 size=700x361
2026-12-03 15:43:18 UTC  CROP  P11 P11_c01.jpg scan_box=389,1579,688,1675 size=700x225
2026-12-03 15:43:18 UTC  CROP  P15 P15_c01.jpg scan_box=711,1803,928,1898 size=700x306
2026-12-03 15:43:18 UTC  CROP  P17 P17_c01.jpg scan_box=586,1957,905,2031 size=700x162
2026-12-03 15:44:17 UTC  READINGS  places=12 letters=12 seen_sha256=00714622ded1cce680708c55a078a404ef6ec73436a270677eba8f2cc0fb897d
2026-12-03 15:46:19 UTC  APPLY  places=12 changed=10 page_sha256=d90d872a6b52a91731eb18ab16af87a9f863ed1ace4bf85af7b46683de51cd13 answers_sha256=05afe9e33f23c28b65594429a13d4d434bc6283e7b435dd55a5049d71ababdc7 unknown_commands=0
2026-12-03 15:46:19 UTC  DONE  all conditions hold
2026-12-03 15:58:32 UTC  DONE  all conditions hold
```
