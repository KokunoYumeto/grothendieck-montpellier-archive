# How the run worked: Q157x2_87_157-2_434

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_87_157-2_434

Page: cote 157-2, scan 434. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:04 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=22
2026-12-03 15:42:14 UTC  CROP  P03 P03_c01.jpg scan_box=1213,337,1392,402 size=700x254
2026-12-03 15:42:15 UTC  CROP  P04 P04_c01.jpg scan_box=306,451,638,526 size=700x158
2026-12-03 15:42:16 UTC  CROP  P05 P05_c01.jpg scan_box=346,637,412,704 size=690x700
2026-12-03 15:42:17 UTC  CROP  P07 P07_c01.jpg scan_box=1308,979,1452,1063 size=700x408
2026-12-03 15:42:17 UTC  CROP  P07 P07_c02.jpg scan_box=890,991,1010,1066 size=700x438
2026-12-03 15:42:18 UTC  CROP  P10 P10_c01.jpg scan_box=1487,1070,1651,1130 size=700x256
2026-12-03 15:42:19 UTC  CROP  P11 P11_c01.jpg scan_box=342,1167,474,1216 size=700x260
2026-12-03 15:42:19 UTC  CROP  P12 P12_c01.jpg scan_box=211,1218,319,1283 size=700x421
2026-12-03 15:42:20 UTC  CROP  P15 P15_c01.jpg scan_box=1072,1285,1252,1349 size=700x249
2026-12-03 15:42:20 UTC  CROP  P18 P18_c01.jpg scan_box=730,1516,1116,1573 size=700x103
2026-12-03 15:42:21 UTC  CROP  P19 P19_c01.jpg scan_box=601,1582,991,1649 size=700x120
2026-12-03 15:42:21 UTC  CROP  P20 P20_c01.jpg scan_box=740,1623,984,1707 size=700x241
2026-12-03 15:42:22 UTC  CROP  P21 P21_c01.jpg scan_box=233,2167,513,2241 size=700x185
2026-12-03 15:43:59 UTC  READINGS  places=12 letters=12 seen_sha256=6fb8a3092c53ee326dfb2acb1b36c0ba4961f00313ea092e90d18ce24086aa3b
2026-12-03 15:45:43 UTC  CROP  P21 P21_c02.jpg scan_box=79,2147,666,2224 size=700x92 on=page.jpg
2026-12-03 15:45:44 UTC  CROP  P21 P21_c03.jpg scan_box=1408,2028,1664,2160 size=700x361 on=page.jpg
2026-12-03 15:47:55 UTC  APPLY  places=12 changed=8 page_sha256=149c477f2edcd88445abcaa367103d7dd5589855357220b47e032c502765af7d answers_sha256=9983e4aed8238c9c7e07567e4a9f0f61f78deb6ac1f2f7192d5cbed7d972efc1 unknown_commands=0
2026-12-03 15:47:55 UTC  DONE  all conditions hold
```
