# How the run worked: Q45_02_45_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_02_45_013

Page: cote 45, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 14:48:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:39:20 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=26
2026-12-03 14:40:35 UTC  CROP  P01 P01_c01.jpg scan_box=280,83,516,168 size=700x252
2026-12-03 14:40:36 UTC  CROP  P02 P02_c01.jpg scan_box=1141,208,1231,280 size=700x560
2026-12-03 14:40:37 UTC  CROP  P03 P03_c01.jpg scan_box=1609,340,1663,418 size=485x700
2026-12-03 14:40:37 UTC  CROP  P04 P04_c01.jpg scan_box=446,430,593,517 size=700x414
2026-12-03 14:40:38 UTC  CROP  P04 P04_c02.jpg scan_box=630,429,928,524 size=700x223
2026-12-03 14:40:39 UTC  CROP  P05 P05_c01.jpg scan_box=1289,438,1593,539 size=700x233
2026-12-03 14:40:39 UTC  CROP  P06 P06_c01.jpg scan_box=607,564,1181,665 size=700x123
2026-12-03 14:40:40 UTC  CROP  P07 P07_c01.jpg scan_box=937,751,1293,857 size=700x208
2026-12-03 14:40:41 UTC  CROP  P08 P08_c01.jpg scan_box=349,878,535,962 size=700x316
2026-12-03 14:40:41 UTC  CROP  P09 P09_c01.jpg scan_box=1061,878,1255,965 size=700x314
2026-12-03 14:40:42 UTC  CROP  P13 P13_c01.jpg scan_box=351,1245,513,1337 size=700x398
2026-12-03 14:40:43 UTC  CROP  P14 P14_c01.jpg scan_box=574,1248,784,1331 size=700x277
2026-12-03 14:40:43 UTC  CROP  P15 P15_c01.jpg scan_box=1314,1234,1502,1326 size=700x343
2026-12-03 14:40:44 UTC  CROP  P16 P16_c01.jpg scan_box=349,1335,622,1423 size=700x226
2026-12-03 14:40:45 UTC  CROP  P19 P19_c01.jpg scan_box=697,1420,951,1508 size=700x243
2026-12-03 14:40:46 UTC  CROP  P21 P21_c01.jpg scan_box=592,1633,952,1719 size=700x167
2026-12-03 14:40:46 UTC  CROP  P21 P21_c02.jpg scan_box=946,1616,1265,1717 size=700x222
2026-12-03 14:40:47 UTC  CROP  P22 P22_c01.jpg scan_box=1042,1696,1401,1785 size=700x174
2026-12-03 14:40:48 UTC  CROP  P23 P23_c01.jpg scan_box=667,1820,809,1892 size=700x355
2026-12-03 14:40:49 UTC  CROP  P24 P24_c01.jpg scan_box=807,1802,1104,1882 size=700x189
2026-12-03 14:40:50 UTC  CROP  P26 P26_c01.jpg scan_box=1455,1890,1652,1987 size=700x345
2026-12-03 14:42:09 UTC  CROP  P26 P26_c02.jpg scan_box=1579,1926,1672,1990 size=700x482
2026-12-03 14:42:09 UTC  CROP  P22 P22_c02.jpg scan_box=1174,1710,1306,1784 size=700x392
2026-12-03 14:43:16 UTC  READINGS  places=19 letters=35 seen_sha256=4416cf8ec94f5bd0ad12e7ce06ef8c210374d8f970e6a5ee9e3cf4939d997474
2026-12-03 14:48:21 UTC  APPLY  places=19 changed=9 page_sha256=ef9100755d198fdb2305aa352cf64798b591a938628ac382396aeea56c87c977 answers_sha256=6bfb48b5db1218663ad38a6407d102c5f82d8bb51dcc44bdf1c423b71ae6310f unknown_commands=0
2026-12-03 14:48:21 UTC  DONE  all conditions hold
```
