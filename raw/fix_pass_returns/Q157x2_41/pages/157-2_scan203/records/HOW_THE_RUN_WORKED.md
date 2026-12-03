# How the run worked: Q157x2_41_157-2_203

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_41_157-2_203

Page: cote 157-2, scan 203. Written by tools/done.py from out/progress.log, 2026-12-03 18:13:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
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
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:08:37 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=19
2026-12-03 18:09:25 UTC  CROP  P01 P01_c01.jpg scan_box=581,151,747,239 size=700x371
2026-12-03 18:09:25 UTC  CROP  P01 P01_c02.jpg scan_box=1030,147,1208,229 size=700x322
2026-12-03 18:09:25 UTC  CROP  P03 P03_c01.jpg scan_box=1022,432,1340,579 size=700x324
2026-12-03 18:09:26 UTC  CROP  P07 P07_c01.jpg scan_box=1070,741,1629,883 size=700x178
2026-12-03 18:09:26 UTC  CROP  P10 P10_c01.jpg scan_box=412,1244,516,1353 size=668x700
2026-12-03 18:09:26 UTC  CROP  P11 P11_c01.jpg scan_box=388,1344,567,1420 size=700x297
2026-12-03 18:09:26 UTC  CROP  P13 P13_c01.jpg scan_box=657,1569,912,1665 size=700x264
2026-12-03 18:09:26 UTC  CROP  P14 P14_c01.jpg scan_box=343,1676,509,1777 size=700x426
2026-12-03 18:09:27 UTC  CROP  P15 P15_c01.jpg scan_box=1156,1756,1426,1840 size=700x218
2026-12-03 18:09:44 UTC  CROP  P13 P13_c02.jpg scan_box=1310,1590,1439,1645 size=700x298
2026-12-03 18:10:20 UTC  CROP  P03 P03_c02.jpg scan_box=575,443,712,523 size=700x409
2026-12-03 18:10:50 UTC  READINGS  places=8 letters=8 seen_sha256=153fb930052ce3e5c41972a60039f982226c34bc6d49dd3225c9369e97dc45c6
2026-12-03 18:13:23 UTC  APPLY  places=8 changed=7 page_sha256=703649d7c23c5f4341d03b88e675f434d445085aa7283fad05eb39379f78e5cb answers_sha256=4a54cf52d91fed90c093c981410442a0980b41c1769f4cd24419068e52d04878 unknown_commands=0
2026-12-03 18:13:23 UTC  DONE  all conditions hold
```
