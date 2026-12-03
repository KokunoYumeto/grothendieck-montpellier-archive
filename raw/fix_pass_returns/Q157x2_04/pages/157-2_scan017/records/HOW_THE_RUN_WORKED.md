# How the run worked: Q157x2_04_157-2_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_04_157-2_017

Page: cote 157-2, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:51 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=24
2026-12-03 15:24:06 UTC  CROP  P02 P02_c01.jpg scan_box=482,326,626,408 size=700x399
2026-12-03 15:24:06 UTC  CROP  P03 P03_c01.jpg scan_box=802,325,912,395 size=700x445
2026-12-03 15:24:06 UTC  CROP  P04 P04_c01.jpg scan_box=843,402,925,504 size=563x700
2026-12-03 15:24:06 UTC  CROP  P05 P05_c01.jpg scan_box=624,531,706,593 size=700x529
2026-12-03 15:24:07 UTC  CROP  P06 P06_c01.jpg scan_box=1017,589,1203,670 size=700x305
2026-12-03 15:24:07 UTC  CROP  P07 P07_c01.jpg scan_box=291,734,373,786 size=700x444
2026-12-03 15:24:07 UTC  CROP  P09 P09_c01.jpg scan_box=647,969,818,1065 size=700x393
2026-12-03 15:24:07 UTC  CROP  P09 P09_c02.jpg scan_box=1200,927,1376,1011 size=700x334
2026-12-03 15:24:08 UTC  CROP  P10 P10_c01.jpg scan_box=1043,1160,1215,1240 size=700x326
2026-12-03 15:24:08 UTC  CROP  P15 P15_c01.jpg scan_box=614,1526,878,1619 size=700x247
2026-12-03 15:24:08 UTC  CROP  P18 P18_c01.jpg scan_box=1490,1576,1558,1641 size=700x669
2026-12-03 15:24:08 UTC  CROP  P20 P20_c01.jpg scan_box=1086,1697,1287,1762 size=700x226
2026-12-03 15:24:09 UTC  CROP  P21 P21_c01.jpg scan_box=645,1856,825,1938 size=700x319
2026-12-03 15:24:09 UTC  CROP  P21 P21_c02.jpg scan_box=618,1936,858,2068 size=700x385
2026-12-03 15:24:09 UTC  CROP  P24 P24_c01.jpg scan_box=1319,2255,1529,2319 size=700x213
2026-12-03 15:25:17 UTC  READINGS  places=13 letters=13 seen_sha256=b9a1aad8689bc37467018034127963ffb363beaa4800b1002c7ab5222a8d5e6c
2026-12-03 15:26:31 UTC  CROP  P09 P09_c03.jpg scan_box=260,1018,346,1098 size=700x651
2026-12-03 15:26:31 UTC  CROP  P23 P23_c01.jpg scan_box=1028,2247,1234,2322 size=700x255
2026-12-03 15:28:19 UTC  APPLY  places=13 changed=6 page_sha256=205a8f9795d76c49ea52c088cc991a89bbb6cdd6e43cad1df2a109c833a61158 answers_sha256=4d5b85e3eb41653b9196bff27c8b45da4da732d8eb7974dccb4cc48943ecf6ca unknown_commands=0
2026-12-03 15:28:19 UTC  DONE  all conditions hold
2026-12-03 16:00:48 UTC  APPLY  places=13 changed=5 page_sha256=7542328e364a1aa25c7ebdba9f83b3410ea6c96cb4798d2866c8a525e27a61ce answers_sha256=ba6036f80403bec921ce949ed24ae03166e7ecb6490a62ba9b0abe3c66df0eb9 unknown_commands=0
2026-12-03 16:00:48 UTC  DONE  all conditions hold
2026-12-03 16:01:19 UTC  DONE  all conditions hold
```
