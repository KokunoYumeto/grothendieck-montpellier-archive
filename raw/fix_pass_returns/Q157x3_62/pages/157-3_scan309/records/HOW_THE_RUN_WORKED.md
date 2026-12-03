# How the run worked: Q157x3_62_157-3_309

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_62_157-3_309

Page: cote 157-3, scan 309. Written by tools/done.py from out/progress.log, 2026-12-03 16:15:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:07:40 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=20
2026-12-03 16:09:13 UTC  CROP  P01 P01_c01.jpg scan_box=906,227,1493,347 size=700x143
2026-12-03 16:09:13 UTC  CROP  P03 P03_c01.jpg scan_box=1204,327,1297,397 size=700x527
2026-12-03 16:09:13 UTC  CROP  P04 P04_c01.jpg scan_box=578,430,695,530 size=700x598
2026-12-03 16:09:14 UTC  CROP  P04 P04_c02.jpg scan_box=1008,417,1391,515 size=700x179
2026-12-03 16:09:14 UTC  CROP  P06 P06_c01.jpg scan_box=559,627,691,698 size=700x377
2026-12-03 16:09:14 UTC  CROP  P06 P06_c02.jpg scan_box=867,598,1044,685 size=700x344
2026-12-03 16:09:14 UTC  CROP  P07 P07_c01.jpg scan_box=767,776,1052,855 size=700x194
2026-12-03 16:09:14 UTC  CROP  P09 P09_c01.jpg scan_box=967,1284,1053,1362 size=700x635
2026-12-03 16:09:15 UTC  CROP  P13 P13_c01.jpg scan_box=452,2098,683,2188 size=700x273
2026-12-03 16:09:15 UTC  CROP  P14 P14_c01.jpg scan_box=1003,2051,1224,2145 size=700x298
2026-12-03 16:09:15 UTC  CROP  P15 P15_c01.jpg scan_box=406,2203,545,2271 size=700x342
2026-12-03 16:09:15 UTC  CROP  P18 P18_c01.jpg scan_box=1439,2132,1573,2198 size=700x345
2026-12-03 16:09:15 UTC  CROP  P20 P20_c01.jpg scan_box=1455,2183,1653,2287 size=700x368
2026-12-03 16:11:11 UTC  READINGS  places=11 letters=11 seen_sha256=737377afdd60a3c444543831cebcd75de5adeea6a204369e78ad7920ddb0872b
2026-12-03 16:14:01 UTC  CROP  P14 P14_c02.jpg scan_box=1241,2046,1486,2147 size=700x289
2026-12-03 16:15:26 UTC  APPLY  places=11 changed=7 page_sha256=cfcf7170f1d210b57f27e1ecc113ab00a6b42ababeb34ed1c59759ac0d8f223f answers_sha256=824052c5140873b80fb35d7cc0330371a583a43f4c20b6cf709d969fb9060007 unknown_commands=0
2026-12-03 16:15:26 UTC  DONE  all conditions hold
```
