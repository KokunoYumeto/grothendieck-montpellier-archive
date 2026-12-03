# How the run worked: Q157x5a_24_157-5_648

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_24_157-5_648

Page: cote 157-5, scan 648. Written by tools/done.py from out/progress.log, 2026-12-03 17:32:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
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
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:15:14 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=27
2026-12-03 17:16:20 UTC  CROP  P02 P02_c01.jpg scan_box=1269,64,1532,167 size=700x274
2026-12-03 17:16:20 UTC  CROP  P03 P03_c01.jpg scan_box=459,140,815,206 size=700x130
2026-12-03 17:16:21 UTC  CROP  P03 P03_c02.jpg scan_box=788,128,1170,194 size=700x121
2026-12-03 17:16:21 UTC  CROP  P07 P07_c01.jpg scan_box=720,509,876,610 size=700x453
2026-12-03 17:16:22 UTC  CROP  P12 P12_c01.jpg scan_box=283,1059,665,1194 size=700x247
2026-12-03 17:16:22 UTC  CROP  P14 P14_c01.jpg scan_box=489,1164,591,1260 size=700x659
2026-12-03 17:16:23 UTC  CROP  P16 P16_c01.jpg scan_box=927,1076,1453,1198 size=700x162
2026-12-03 17:16:23 UTC  CROP  P19 P19_c01.jpg scan_box=1360,1285,1556,1386 size=700x361
2026-12-03 17:16:24 UTC  CROP  P20 P20_c01.jpg scan_box=433,1544,554,1639 size=700x550
2026-12-03 17:16:24 UTC  CROP  P22 P22_c01.jpg scan_box=301,1648,385,1748 size=588x700
2026-12-03 17:16:24 UTC  CROP  P25 P25_c01.jpg scan_box=831,1876,969,1956 size=700x406
2026-12-03 17:16:25 UTC  CROP  P28 P28_c01.jpg scan_box=15,163,259,510 size=492x700 on=page.jpg
2026-12-03 17:20:08 UTC  READINGS  places=11 letters=11 seen_sha256=23d5c3eb75ea25a85458c8aacaa75cda1272e71f0e7fc95685dbb2a8686b591c
2026-12-03 17:23:09 UTC  CROP  X01 X01_c01.jpg scan_box=281,1070,614,1187 size=700x246 on=G02
2026-12-03 17:23:10 UTC  CROP  X02 X02_c01.jpg scan_box=872,1543,1011,1636 size=700x468 on=G03
2026-12-03 17:23:10 UTC  CROP  X03 X03_c01.jpg scan_box=1367,2098,1516,2217 size=700x559 on=G03
2026-12-03 17:25:14 UTC  APPLY  places=11 changed=12 page_sha256=0ca7ae6fb4bb5aeeb6eb300e43c54dcb5688632b598c8d5ef7128ab06783c562 answers_sha256=544915def9b520080b6db3892c368dc894e2b4561162f37ab8646d28cab83199 unknown_commands=0
2026-12-03 17:25:14 UTC  DONE  all conditions hold
2026-12-03 17:32:17 UTC  DONE  all conditions hold
```
