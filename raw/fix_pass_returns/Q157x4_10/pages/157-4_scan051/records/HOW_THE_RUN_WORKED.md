# How the run worked: Q157x4_10_157-4_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_10_157-4_051

Page: cote 157-4, scan 51. Written by tools/done.py from out/progress.log, 2026-12-03 16:42:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:21:56 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=15
2026-12-03 16:22:55 UTC  CROP  P01 P01_c01.jpg scan_box=1217,358,1622,462 size=700x180
2026-12-03 16:22:55 UTC  CROP  P02 P02_c01.jpg scan_box=1117,489,1389,575 size=700x221
2026-12-03 16:22:55 UTC  CROP  P03 P03_c01.jpg scan_box=1476,1035,1611,1118 size=700x430
2026-12-03 16:22:56 UTC  CROP  P05 P05_c01.jpg scan_box=405,1298,560,1386 size=700x397
2026-12-03 16:22:56 UTC  CROP  P06 P06_c01.jpg scan_box=1165,1246,1283,1344 size=700x581
2026-12-03 16:22:56 UTC  CROP  P07 P07_c01.jpg scan_box=1469,1235,1635,1334 size=700x417
2026-12-03 16:22:56 UTC  CROP  P08 P08_c01.jpg scan_box=335,1637,448,1757 size=659x700
2026-12-03 16:22:56 UTC  CROP  P09 P09_c01.jpg scan_box=528,1848,777,1945 size=700x273
2026-12-03 16:22:56 UTC  CROP  P11 P11_c01.jpg scan_box=724,1985,1096,2090 size=700x198
2026-12-03 16:22:57 UTC  CROP  P13 P13_c01.jpg scan_box=269,2194,420,2297 size=700x477
2026-12-03 16:22:57 UTC  CROP  P14 P14_c01.jpg scan_box=808,2138,940,2276 size=670x700
2026-12-03 16:22:57 UTC  CROP  P15 P15_c01.jpg scan_box=1201,2204,1303,2299 size=700x652
2026-12-03 16:22:57 UTC  CROP  P12 P12_c01.jpg scan_box=1218,1988,1622,2117 size=700x224
2026-12-03 16:25:33 UTC  READINGS  places=12 letters=12 seen_sha256=a61a29a695519e7bb21594e2cad4df40ed249a6f3280f550c2d1c3e2832ce75b
2026-12-03 16:28:36 UTC  CROP  P08 P08_c02.jpg scan_box=405,1649,581,1748 size=700x394
2026-12-03 16:30:33 UTC  APPLY  places=12 changed=10 page_sha256=d11ab12515028c4a60362cf9a29bb81f292b96d20fffecdbe479a985e9511b56 answers_sha256=3f0e090e09470b14acc99e6cdacd3f1d28c625e5995c33641c7d47e3ec12546b unknown_commands=0
2026-12-03 16:30:33 UTC  DONE  all conditions hold
2026-12-03 16:42:54 UTC  DONE  all conditions hold
```
