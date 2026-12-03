# How the run worked: Q157x2_52_157-2_258

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_52_157-2_258

Page: cote 157-2, scan 258. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:42 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=27
2026-12-03 15:36:21 UTC  CROP  P02 P02_c01.jpg scan_box=532,167,720,241 size=700x276
2026-12-03 15:36:22 UTC  CROP  P03 P03_c01.jpg scan_box=1013,163,1103,237 size=700x576
2026-12-03 15:36:22 UTC  CROP  P06 P06_c01.jpg scan_box=231,553,493,629 size=700x203 on=G02
2026-12-03 15:36:22 UTC  CROP  P08 P08_c01.jpg scan_box=247,623,514,712 size=700x233
2026-12-03 15:36:22 UTC  CROP  P10 P10_c01.jpg scan_box=1485,585,1618,658 size=700x384
2026-12-03 15:36:23 UTC  CROP  P13 P13_c01.jpg scan_box=803,959,996,1166 size=653x700
2026-12-03 15:36:23 UTC  CROP  P14 P14_c01.jpg scan_box=778,1172,982,1258 size=700x295
2026-12-03 15:36:23 UTC  CROP  P15 P15_c01.jpg scan_box=1285,1148,1407,1235 size=700x499
2026-12-03 15:36:24 UTC  CROP  P16 P16_c01.jpg scan_box=499,1382,716,1473 size=700x294
2026-12-03 15:36:24 UTC  CROP  P21 P21_c01.jpg scan_box=462,1633,698,1722 size=700x264
2026-12-03 15:36:24 UTC  CROP  P22 P22_c01.jpg scan_box=925,1697,1173,1781 size=700x237
2026-12-03 15:36:24 UTC  CROP  P23 P23_c01.jpg scan_box=386,2028,532,2125 size=700x465
2026-12-03 15:36:25 UTC  CROP  P26 P26_c01.jpg scan_box=601,2132,887,2340 size=700x509
2026-12-03 15:36:25 UTC  CROP  P27 P27_c01.jpg scan_box=1442,2192,1529,2281 size=684x700
2026-12-03 15:36:25 UTC  CROP  P28 P28_c01.jpg scan_box=11,685,395,1204 size=518x700 on=page.jpg
2026-12-03 15:36:25 UTC  CROP  P28 P28_c02.jpg scan_box=179,458,566,885 size=634x700 on=page.jpg
2026-12-03 15:36:25 UTC  CROP  P30 P30_c01.jpg scan_box=23,1881,418,2327 size=620x700 on=G04
2026-12-03 15:36:26 UTC  CROP  P30 P30_c02.jpg scan_box=176,1539,549,2027 size=535x700 on=G04
2026-12-03 15:37:43 UTC  READINGS  places=16 letters=16 seen_sha256=0216d2cd3c0bac3bf8dedea8bd749df509d3e7531631d61fd03e0876ba2b191d
2026-12-03 15:39:42 UTC  CROP  P13 P13_c02.jpg scan_box=546,1003,718,1095 size=700x374
2026-12-03 15:39:42 UTC  CROP  X01 X01_c01.jpg scan_box=1188,574,1325,651 size=700x393 on=G02
2026-12-03 15:41:39 UTC  APPLY  places=16 changed=16 page_sha256=199fa9888f692629dc53b179d116be21a1f95483da56bb988f51f20989b92771 answers_sha256=eddb8dcefed1059599958efb08c679d5cfd765bc1e5a1c6b493f8e7fc816a293 unknown_commands=0
2026-12-03 15:41:39 UTC  DONE  all conditions hold
2026-12-03 15:58:31 UTC  DONE  all conditions hold
```
