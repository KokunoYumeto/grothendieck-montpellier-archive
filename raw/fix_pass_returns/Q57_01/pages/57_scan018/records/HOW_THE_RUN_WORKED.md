# How the run worked: Q57_01_57_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_01_57_018

Page: cote 57, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:23 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=11
2026-12-03 15:37:39 UTC  CROP  P01 P01_c01.jpg scan_box=175,101,567,173 size=700x129
2026-12-03 15:37:40 UTC  CROP  P01 P01_c02.jpg scan_box=503,197,665,268 size=700x307
2026-12-03 15:37:40 UTC  CROP  P02 P02_c01.jpg scan_box=166,345,310,414 size=700x335
2026-12-03 15:37:40 UTC  CROP  P03 P03_c01.jpg scan_box=541,409,865,494 size=700x184
2026-12-03 15:37:41 UTC  CROP  P04 P04_c01.jpg scan_box=1330,728,1648,850 size=700x269
2026-12-03 15:37:41 UTC  CROP  P04 P04_c02.jpg scan_box=1443,647,1718,785 size=700x351
2026-12-03 15:37:42 UTC  CROP  P05 P05_c01.jpg scan_box=106,1202,532,1298 size=700x158
2026-12-03 15:37:42 UTC  CROP  P06 P06_c01.jpg scan_box=460,1331,634,1409 size=700x314
2026-12-03 15:37:42 UTC  CROP  P06 P06_c02.jpg scan_box=671,1346,1019,1499 size=700x308
2026-12-03 15:37:43 UTC  CROP  P07 P07_c01.jpg scan_box=1149,1516,1338,1592 size=700x281
2026-12-03 15:37:43 UTC  CROP  P08 P08_c01.jpg scan_box=386,1696,666,1780 size=700x210
2026-12-03 15:37:43 UTC  CROP  P09 P09_c01.jpg scan_box=418,1784,700,1944 size=700x397
2026-12-03 15:37:44 UTC  CROP  P10 P10_c01.jpg scan_box=1254,1804,1387,1947 size=651x700
2026-12-03 15:37:44 UTC  CROP  P10 P10_c02.jpg scan_box=1580,1769,1725,1908 size=700x671
2026-12-03 15:37:44 UTC  CROP  P11 P11_c01.jpg scan_box=675,2028,788,2160 size=599x700 on=G06
2026-12-03 15:38:45 UTC  READINGS  places=10 letters=20 seen_sha256=13b49f4d9420c37f9a86a999d73553e85f22819dbe5b6f4cbc83fba8fc96b75b
2026-12-03 15:40:20 UTC  APPLY  places=10 changed=5 page_sha256=072ec444efdd80f62ea562dfd0f8e5ccf1c4c253cba648c0833dddf8edd23336 answers_sha256=f0044837514f62195c3af8a09ffbcfe49e459cf0996f1e5d17dc60bf1c258e4d unknown_commands=0
2026-12-03 15:40:20 UTC  DONE  all conditions hold
2026-12-03 16:02:27 UTC  DONE  all conditions hold
```
