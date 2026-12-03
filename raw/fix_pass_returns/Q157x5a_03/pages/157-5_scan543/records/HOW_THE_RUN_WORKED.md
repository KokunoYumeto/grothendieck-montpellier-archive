# How the run worked: Q157x5a_03_157-5_543

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_03_157-5_543

Page: cote 157-5, scan 543. Written by tools/done.py from out/progress.log, 2026-12-03 17:51:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:39:32 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=27
2026-12-03 17:40:32 UTC  CROP  P01 P01_c01.jpg scan_box=713,9,823,78 size=700x439
2026-12-03 17:40:33 UTC  CROP  P06 P06_c01.jpg scan_box=1453,337,1650,434 size=700x345
2026-12-03 17:40:34 UTC  CROP  P10 P10_c01.jpg scan_box=1368,571,1640,673 size=700x262
2026-12-03 17:40:34 UTC  CROP  P11 P11_c01.jpg scan_box=407,808,1022,982 size=700x198
2026-12-03 17:40:35 UTC  CROP  P12 P12_c01.jpg scan_box=753,922,1078,1123 size=700x433
2026-12-03 17:40:36 UTC  CROP  P12 P12_c02.jpg scan_box=1277,890,1657,1035 size=700x267
2026-12-03 17:40:37 UTC  CROP  P12 P12_c03.jpg scan_box=1281,1039,1677,1131 size=700x163 on=G03
2026-12-03 17:40:37 UTC  CROP  P16 P16_c01.jpg scan_box=586,1353,824,1516 size=700x479
2026-12-03 17:40:38 UTC  CROP  P16 P16_c02.jpg scan_box=921,1364,1331,1478 size=700x195
2026-12-03 17:40:39 UTC  CROP  P17 P17_c01.jpg scan_box=1355,1339,1662,1467 size=700x292
2026-12-03 17:40:40 UTC  CROP  P20 P20_c01.jpg scan_box=1334,1739,1494,1807 size=700x298
2026-12-03 17:40:40 UTC  CROP  P21 P21_c01.jpg scan_box=606,1857,766,1944 size=700x381
2026-12-03 17:40:41 UTC  CROP  P24 P24_c01.jpg scan_box=566,1950,920,2047 size=700x192
2026-12-03 17:40:42 UTC  CROP  P26 P26_c01.jpg scan_box=377,2040,766,2129 size=700x160
2026-12-03 17:42:29 UTC  READINGS  places=11 letters=11 seen_sha256=d4846b171ee131998acc5919dd84235b3e2f9caca3e764f20f9592be37e2b2ed
2026-12-03 17:46:03 UTC  APPLY  places=11 changed=7 page_sha256=507e0ee75cfffb1d4a46657ab655c2c10db8468cebf8892e0b8105634ca3d72f answers_sha256=e472e8938e28b2f91dd22e21fe599bcc75356b6113ce03d83ead25349144197c unknown_commands=0
2026-12-03 17:46:03 UTC  DONE  all conditions hold
2026-12-03 17:51:37 UTC  DONE  all conditions hold
```
