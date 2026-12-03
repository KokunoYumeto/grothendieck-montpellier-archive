# How the run worked: Q157x2_17_157-2_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_17_157-2_085

Page: cote 157-2, scan 85. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:05 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=18
2026-12-03 15:43:41 UTC  CROP  P01 P01_c01.jpg scan_box=549,213,1107,315 size=700x128
2026-12-03 15:43:41 UTC  CROP  P02 P02_c01.jpg scan_box=781,428,938,525 size=700x432
2026-12-03 15:43:42 UTC  CROP  P04 P04_c01.jpg scan_box=822,726,973,815 size=700x413
2026-12-03 15:43:42 UTC  CROP  P04 P04_c02.jpg scan_box=1285,693,1677,842 size=700x266 on=page.jpg
2026-12-03 15:43:42 UTC  CROP  P05 P05_c01.jpg scan_box=942,948,1313,1037 size=700x168
2026-12-03 15:43:43 UTC  CROP  P07 P07_c01.jpg scan_box=266,1428,373,1499 size=700x464
2026-12-03 15:43:43 UTC  CROP  P11 P11_c01.jpg scan_box=922,1631,1142,1734 size=700x328
2026-12-03 15:43:43 UTC  CROP  P12 P12_c01.jpg scan_box=953,1726,1096,1816 size=700x441
2026-12-03 15:43:44 UTC  CROP  P14 P14_c01.jpg scan_box=300,1980,369,2046 size=700x670
2026-12-03 15:43:44 UTC  CROP  P18 P18_c01.jpg scan_box=1365,2223,1650,2315 size=700x226
2026-12-03 15:44:18 UTC  READINGS  places=9 letters=9 seen_sha256=e241882de6ad3cb793f4b122bf8760c33e434b64e0138ccc861b1774e2b411c4
2026-12-03 15:44:59 UTC  CROP  P04 P04_c03.jpg scan_box=1081,753,1208,848 size=700x524
2026-12-03 15:45:44 UTC  APPLY  places=9 changed=6 page_sha256=92440618a545e95dd050b60699194f02dbb67b64ded122fc0b996875adf87b9b answers_sha256=c6426dff22f516b3ba179d906fda82679e58d6d91633b23a01af7b566aa90512 unknown_commands=0
2026-12-03 15:45:45 UTC  DONE  all conditions hold
2026-12-03 16:01:24 UTC  DONE  all conditions hold
```
