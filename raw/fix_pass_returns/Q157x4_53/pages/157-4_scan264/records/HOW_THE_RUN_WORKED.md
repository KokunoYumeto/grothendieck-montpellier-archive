# How the run worked: Q157x4_53_157-4_264

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_53_157-4_264

Page: cote 157-4, scan 264. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 6 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:52 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=14
2026-12-03 15:46:10 UTC  CROP  P02 P02_c01.jpg scan_box=1028,125,1107,186 size=700x541
2026-12-03 15:46:11 UTC  CROP  P04 P04_c01.jpg scan_box=1220,172,1588,258 size=700x164
2026-12-03 15:46:11 UTC  CROP  P06 P06_c01.jpg scan_box=688,413,843,574 size=674x700
2026-12-03 15:46:12 UTC  CROP  P06 P06_c02.jpg scan_box=854,447,1023,525 size=700x323
2026-12-03 15:46:13 UTC  CROP  P08 P08_c01.jpg scan_box=493,710,627,805 size=700x496
2026-12-03 15:46:13 UTC  CROP  P10 P10_c01.jpg scan_box=1060,1125,1309,1218 size=700x261
2026-12-03 15:46:14 UTC  CROP  P11 P11_c01.jpg scan_box=603,1261,826,1365 size=700x326
2026-12-03 15:46:15 UTC  CROP  X01 X01_c01.jpg scan_box=524,69,797,142 size=700x187 on=G01
2026-12-03 15:47:53 UTC  CROP  P08 P08_c02.jpg scan_box=590,711,668,796 size=642x700
2026-12-03 15:48:08 UTC  READINGS  places=6 letters=6 seen_sha256=9836173081d9fece5191b6efbe823e4ecf9f4a8f4b889c1c6c145436e167310f
2026-12-03 15:49:21 UTC  APPLY  places=6 changed=6 page_sha256=91ef026818bb0f98bc9f688e2e7d752811fd804538b5b8cd25bca7a134798188 answers_sha256=e26f4105449bf37c1e8742a24e7655c212e9d4361a273fac61316ae8c5452f2e unknown_commands=0
2026-12-03 15:49:21 UTC  DONE  all conditions hold
```
