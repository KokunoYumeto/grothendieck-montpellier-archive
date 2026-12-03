# How the run worked: Q157x5_81_157-5_409

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_81_157-5_409

Page: cote 157-5, scan 409. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:07 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=14
2026-12-03 15:49:05 UTC  CROP  P01 P01_c01.jpg scan_box=829,282,1160,367 size=700x180
2026-12-03 15:49:05 UTC  CROP  P02 P02_c01.jpg scan_box=1217,270,1406,359 size=700x330
2026-12-03 15:49:05 UTC  CROP  P04 P04_c01.jpg scan_box=1429,455,1673,571 size=700x333
2026-12-03 15:49:05 UTC  CROP  P05 P05_c01.jpg scan_box=805,948,991,1045 size=700x365
2026-12-03 15:49:06 UTC  CROP  P05 P05_c02.jpg scan_box=491,1100,705,1190 size=700x294 on=G03
2026-12-03 15:49:06 UTC  CROP  P06 P06_c01.jpg scan_box=1354,1353,1490,1433 size=700x412
2026-12-03 15:49:06 UTC  CROP  P08 P08_c01.jpg scan_box=506,1662,835,1780 size=700x251
2026-12-03 15:49:06 UTC  CROP  P09 P09_c01.jpg scan_box=283,1938,452,2016 size=700x323
2026-12-03 15:49:07 UTC  CROP  P09 P09_c02.jpg scan_box=1170,1788,1455,1922 size=700x329
2026-12-03 15:49:07 UTC  CROP  P11 P11_c01.jpg scan_box=1002,2037,1252,2158 size=700x339
2026-12-03 15:49:07 UTC  CROP  P14 P14_c01.jpg scan_box=1457,2194,1566,2308 size=669x700
2026-12-03 15:51:21 UTC  READINGS  places=9 letters=9 seen_sha256=7a73c231f3b8becf40dd09bbd8d3b519f7f00cb77f68a7a4f9a5fe5f33136c8f
2026-12-03 15:54:20 UTC  APPLY  places=9 changed=6 page_sha256=709dc8d1f5cf9561bf8ec8764e0fe1328aa6f702f7b94e9580e7d59d8d73c648 answers_sha256=0429f531f60bcf08ae25b5b8e3896bb5522930f54ae11c28e82723522d268bea unknown_commands=0
2026-12-03 15:54:20 UTC  DONE  all conditions hold
2026-12-03 15:55:01 UTC  DONE  all conditions hold
```
