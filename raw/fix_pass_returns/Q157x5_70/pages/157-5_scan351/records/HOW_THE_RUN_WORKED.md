# How the run worked: Q157x5_70_157-5_351

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_70_157-5_351

Page: cote 157-5, scan 351. Written by tools/done.py from out/progress.log, 2026-12-03 15:39:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:15 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=12
2026-12-03 15:35:31 UTC  CROP  P01 P01_c01.jpg scan_box=221,202,543,334 size=700x287
2026-12-03 15:35:31 UTC  CROP  P01 P01_c02.jpg scan_box=538,208,752,343 size=700x442
2026-12-03 15:35:32 UTC  CROP  P02 P02_c01.jpg scan_box=928,335,1038,402 size=700x426
2026-12-03 15:35:32 UTC  CROP  P03 P03_c01.jpg scan_box=1194,300,1502,427 size=700x289
2026-12-03 15:35:32 UTC  CROP  P04 P04_c01.jpg scan_box=1351,422,1546,499 size=700x276
2026-12-03 15:35:32 UTC  CROP  P05 P05_c01.jpg scan_box=1080,929,1424,1062 size=700x271
2026-12-03 15:35:33 UTC  CROP  P06 P06_c01.jpg scan_box=1383,1056,1663,1197 size=700x352
2026-12-03 15:35:33 UTC  CROP  P07 P07_c01.jpg scan_box=391,1318,580,1498 size=700x667
2026-12-03 15:35:33 UTC  CROP  P09 P09_c01.jpg scan_box=406,1689,823,1809 size=700x201
2026-12-03 15:35:33 UTC  CROP  P10 P10_c01.jpg scan_box=365,1877,775,2000 size=700x210
2026-12-03 15:35:34 UTC  CROP  P11 P11_c01.jpg scan_box=1201,1939,1507,2073 size=700x307
2026-12-03 15:35:34 UTC  CROP  P12 P12_c01.jpg scan_box=217,2229,638,2336 size=700x178
2026-12-03 15:36:55 UTC  CROP  P01 P01_c03.jpg scan_box=471,182,551,260 size=700x682
2026-12-03 15:36:56 UTC  CROP  P06 P06_c02.jpg scan_box=1522,689,1674,821 size=700x608 on=page.jpg
2026-12-03 15:37:14 UTC  CROP  P06 P06_c03.jpg scan_box=1578,1056,1678,1172 size=603x700 on=page.jpg
2026-12-03 15:37:40 UTC  READINGS  places=11 letters=11 seen_sha256=cefc481ba12812df76a42bab839340595dc9a7859d8eb06c952f7045b3ce7c6c
2026-12-03 15:39:19 UTC  APPLY  places=11 changed=10 page_sha256=ea5f39489915a492523147bb13db07fbfa80b0f438e5a9eda4d83ec5086ce8ff answers_sha256=904dacc1fff97f24404344f4314d4cd89ef071c0c45ba33319d78aed6b7b5486 unknown_commands=0
2026-12-03 15:39:19 UTC  DONE  all conditions hold
```
