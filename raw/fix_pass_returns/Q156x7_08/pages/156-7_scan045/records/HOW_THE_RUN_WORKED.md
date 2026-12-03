# How the run worked: Q156x7_08_156-7_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_08_156-7_045

Page: cote 156-7, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 11:53:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:47:09 UTC  PLACES  places=10 pictures=6 his=1 placed_by_map=8
2026-12-03 11:48:24 UTC  CROP  P01 P01_c01.jpg scan_box=1516,117,1675,215 size=700x431
2026-12-03 11:48:24 UTC  CROP  P02 P02_c01.jpg scan_box=282,486,458,585 size=700x394
2026-12-03 11:48:24 UTC  CROP  P03 P03_c01.jpg scan_box=772,791,1264,930 size=700x198
2026-12-03 11:48:24 UTC  CROP  P04 P04_c01.jpg scan_box=1150,1388,1670,1499 size=700x149
2026-12-03 11:48:24 UTC  CROP  P05 P05_c01.jpg scan_box=1323,1600,1566,1770 size=700x490
2026-12-03 11:48:25 UTC  CROP  P06 P06_c01.jpg scan_box=417,1975,701,2071 size=700x237
2026-12-03 11:48:25 UTC  CROP  P07 P07_c01.jpg scan_box=482,2151,1007,2242 size=700x121
2026-12-03 11:48:25 UTC  CROP  P08 P08_c01.jpg scan_box=306,2271,576,2355 size=700x218
2026-12-03 11:48:25 UTC  CROP  P09 P09_c01.jpg scan_box=24,16,285,465 size=407x700 on=page.jpg
2026-12-03 11:48:25 UTC  CROP  P10 P10_c01.jpg scan_box=16,1066,289,1395 size=581x700 on=page.jpg
2026-12-03 11:49:45 UTC  READINGS  places=10 letters=20 seen_sha256=e9289adaf99481b58601a0cf79a1ad4db98d09c37894cadc21a4599c485b52c1
2026-12-03 11:51:10 UTC  CROP  P02 P02_c02.jpg scan_box=1441,482,1610,568 size=700x356
2026-12-03 11:51:10 UTC  CROP  P03 P03_c02.jpg scan_box=1345,1176,1530,1280 size=700x394
2026-12-03 11:53:46 UTC  APPLY  places=10 changed=6 page_sha256=b3940b5d98e97ab5110a15ba27be8148e325c45282b91a5962c7e88bb4ff9e50 answers_sha256=f81d4bbc8ce321d3e51aebf7dea27bc1b05170dfb3948c1267f220c35ed9bd34 unknown_commands=0
2026-12-03 11:53:46 UTC  DONE  all conditions hold
```
