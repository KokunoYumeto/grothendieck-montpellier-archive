# How the run worked: Q157x2_86_157-2_428

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_86_157-2_428

Page: cote 157-2, scan 428. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 11 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:56:33 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=29
2026-12-03 16:57:25 UTC  CROP  P01 P01_c01.jpg scan_box=260,250,397,309 size=700x301
2026-12-03 16:57:25 UTC  CROP  P02 P02_c01.jpg scan_box=725,342,819,396 size=700x402
2026-12-03 16:57:25 UTC  CROP  P03 P03_c01.jpg scan_box=439,450,552,544 size=700x582
2026-12-03 16:57:25 UTC  CROP  P03 P03_c02.jpg scan_box=1025,444,1162,536 size=700x470
2026-12-03 16:57:26 UTC  CROP  P05 P05_c01.jpg scan_box=260,763,331,837 size=672x700
2026-12-03 16:57:26 UTC  CROP  P06 P06_c01.jpg scan_box=919,801,1078,885 size=700x370
2026-12-03 16:57:26 UTC  CROP  P07 P07_c01.jpg scan_box=543,946,636,1032 size=700x647
2026-12-03 16:57:26 UTC  CROP  P09 P09_c01.jpg scan_box=1052,911,1370,1000 size=700x196
2026-12-03 16:57:26 UTC  CROP  P13 P13_c01.jpg scan_box=1058,1398,1262,1496 size=700x336
2026-12-03 16:57:27 UTC  CROP  P16 P16_c01.jpg scan_box=793,1730,1157,1806 size=700x146
2026-12-03 16:57:27 UTC  CROP  P17 P17_c01.jpg scan_box=614,1864,736,1963 size=700x568 on=G04
2026-12-03 16:57:27 UTC  CROP  P18 P18_c01.jpg scan_box=781,1867,835,1930 size=600x700 on=G04
2026-12-03 16:57:27 UTC  CROP  P22 P22_c01.jpg scan_box=913,2019,1039,2097 size=700x433 on=G04
2026-12-03 16:57:28 UTC  CROP  P23 P23_c01.jpg scan_box=1271,2012,1362,2086 size=700x569 on=G04
2026-12-03 16:57:28 UTC  CROP  P26 P26_c01.jpg scan_box=1069,2086,1372,2179 size=700x215
2026-12-03 16:57:28 UTC  CROP  P27 P27_c01.jpg scan_box=332,2207,713,2297 size=700x165
2026-12-03 16:57:28 UTC  CROP  P29 P29_c01.jpg scan_box=1336,2156,1529,2236 size=700x290
2026-12-03 16:58:41 UTC  READINGS  places=16 letters=16 seen_sha256=c79146ddff372ce8a03227a02b2738ca43be17d2af1e335910ab83176cf61875
2026-12-03 17:00:51 UTC  APPLY  places=16 changed=12 page_sha256=5a2394b4bf543635376a66bbab0ed4502fd6463940a271d6cf13ed41686a3a62 answers_sha256=fb750af4b49ffe9f1a609a0fcd5931df27330b07ddeb3db7e19b5384c8eabe6d unknown_commands=0
2026-12-03 17:00:51 UTC  DONE  all conditions hold
2026-12-03 17:19:56 UTC  DONE  all conditions hold
```
