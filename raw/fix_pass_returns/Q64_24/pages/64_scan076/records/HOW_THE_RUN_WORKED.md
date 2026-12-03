# How the run worked: Q64_24_64_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_24_64_076

Page: cote 64, scan 76. Written by tools/done.py from out/progress.log, 2026-12-03 15:19:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |

Changed without a close-up: P10 (none (G02 x0.78)).

## The log

```
2026-12-03 15:13:03 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=28
2026-12-03 15:14:28 UTC  CROP  P01 P01_c01.jpg scan_box=1256,80,1377,160 size=700x463
2026-12-03 15:14:28 UTC  CROP  P02 P02_c01.jpg scan_box=1320,28,1424,89 size=700x411
2026-12-03 15:14:28 UTC  CROP  P03 P03_c01.jpg scan_box=1376,26,1570,180 size=700x556
2026-12-03 15:14:28 UTC  CROP  P05 P05_c01.jpg scan_box=633,276,884,348 size=700x201
2026-12-03 15:14:29 UTC  CROP  P05 P05_c02.jpg scan_box=246,291,327,347 size=700x484
2026-12-03 15:14:29 UTC  CROP  P06 P06_c01.jpg scan_box=537,462,949,537 size=700x127
2026-12-03 15:14:29 UTC  CROP  P06 P06_c02.jpg scan_box=947,444,1378,531 size=700x141
2026-12-03 15:14:29 UTC  CROP  P08 P08_c01.jpg scan_box=527,667,855,793 size=700x269
2026-12-03 15:14:30 UTC  CROP  P13 P13_c01.jpg scan_box=1167,975,1243,1041 size=700x608
2026-12-03 15:14:30 UTC  CROP  P19 P19_c01.jpg scan_box=969,1460,1131,1533 size=700x315
2026-12-03 15:14:30 UTC  CROP  P24 P24_c01.jpg scan_box=1076,2087,1650,2178 size=700x111
2026-12-03 15:14:30 UTC  CROP  P25 P25_c01.jpg scan_box=1243,2136,1357,2207 size=700x436
2026-12-03 15:14:30 UTC  CROP  P26 P26_c01.jpg scan_box=208,2233,347,2301 size=700x342
2026-12-03 15:14:31 UTC  CROP  P27 P27_c01.jpg scan_box=532,2218,1273,2286 size=700x64
2026-12-03 15:14:31 UTC  CROP  P28 P28_c01.jpg scan_box=464,2256,1209,2341 size=700x80 on=page.jpg
2026-12-03 15:14:31 UTC  CROP  P28 P28_c02.jpg scan_box=1272,2224,1589,2345 size=700x267 on=page.jpg
2026-12-03 15:14:32 UTC  CROP  P29 P29_c01.jpg scan_box=32,2264,148,2349 size=700x513 on=page.jpg
2026-12-03 15:14:32 UTC  CROP  P29 P29_c02.jpg scan_box=740,16,832,68 size=700x396 on=page.jpg
2026-12-03 15:15:14 UTC  CROP  P29 P29_c03.jpg scan_box=1014,638,1664,739 size=700x109 on=G02
2026-12-03 15:16:28 UTC  READINGS  places=15 letters=29 seen_sha256=029d95dd65caa426ad2698538b31ea36a7e6261dd6b77e0037fe44bf409ca66c
2026-12-03 15:19:26 UTC  APPLY  places=15 changed=6 page_sha256=1deec32119a0bf4eb8220b930ad405d763ac41a30e2e8b7db64f7b6a7b5d1267 answers_sha256=6f4e9a205f0079080dcbf9ad4fad9eaa4a3cadd6d8755a19ef041de7f253ec3f unknown_commands=0
2026-12-03 15:19:26 UTC  DONE  all conditions hold
```
