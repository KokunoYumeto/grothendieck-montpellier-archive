# How the run worked: Q157x4_43_157-4_214

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_43_157-4_214

Page: cote 157-4, scan 214. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:57:01 UTC  PLACES  places=10 pictures=7 his=0 placed_by_map=27
2026-12-03 16:58:10 UTC  CROP  P01 P01_c01.jpg scan_box=1149,77,1238,162 size=700x669
2026-12-03 16:58:10 UTC  CROP  P02 P02_c01.jpg scan_box=597,144,666,249 size=460x700
2026-12-03 16:58:11 UTC  CROP  P03 P03_c01.jpg scan_box=71,7,231,463 size=246x700 on=page.jpg
2026-12-03 16:58:11 UTC  CROP  P11 P11_c01.jpg scan_box=336,1332,448,1428 size=700x600
2026-12-03 16:58:11 UTC  CROP  P13 P13_c01.jpg scan_box=455,1345,758,1457 size=700x259
2026-12-03 16:58:11 UTC  CROP  P18 P18_c01.jpg scan_box=452,1601,963,1714 size=700x155
2026-12-03 16:58:11 UTC  CROP  P19 P19_c01.jpg scan_box=350,1739,738,1836 size=700x175
2026-12-03 16:58:12 UTC  CROP  P20 P20_c01.jpg scan_box=827,1834,897,1906 size=681x700
2026-12-03 16:58:12 UTC  CROP  P22 P22_c01.jpg scan_box=935,1993,1149,2111 size=700x386
2026-12-03 16:58:12 UTC  CROP  P28 P28_c01.jpg scan_box=26,1628,419,1825 size=700x351 on=M02
2026-12-03 16:59:03 UTC  CROP  P01 P01_c02.jpg scan_box=1161,78,1269,167 size=700x577
2026-12-03 16:59:03 UTC  CROP  P29 P29_c01.jpg scan_box=7,2045,618,2361 size=700x362 on=page.jpg
2026-12-03 16:59:27 UTC  READINGS  places=10 letters=10 seen_sha256=b54d146c3aed90d87ca5cf392acebac992c3d0eac13a0be968993d00c89084c6
2026-12-03 17:01:29 UTC  CROP  X01 X01_c01.jpg scan_box=979,973,1243,1069 size=700x255 on=G03
2026-12-03 17:02:38 UTC  APPLY  places=10 changed=8 page_sha256=3acc060c372aa1cad00b4d43d84d9743cb2be59dc212e2909fb56f3ea5d456a9 answers_sha256=619e367537a07198128b1a6a72572af48e3de5d5be338cdf29e20f28919f7bf4 unknown_commands=0
2026-12-03 17:02:38 UTC  DONE  all conditions hold
2026-12-03 17:19:17 UTC  DONE  all conditions hold
```
