# How the run worked: Q157x3_11_157-3_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_11_157-3_053

Page: cote 157-3, scan 53. Written by tools/done.py from out/progress.log, 2026-12-03 15:06:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:02:56 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=30
2026-12-03 15:03:33 UTC  CROP  P01 P01_c01.jpg scan_box=1081,67,1153,127 size=700x583
2026-12-03 15:03:33 UTC  CROP  P02 P02_c01.jpg scan_box=189,262,265,316 size=700x497
2026-12-03 15:03:33 UTC  CROP  P02 P02_c02.jpg scan_box=481,219,935,283 size=700x99
2026-12-03 15:03:34 UTC  CROP  P04 P04_c01.jpg scan_box=221,677,286,739 size=700x668
2026-12-03 15:03:34 UTC  CROP  P06 P06_c01.jpg scan_box=441,789,507,834 size=700x477
2026-12-03 15:03:34 UTC  CROP  P07 P07_c01.jpg scan_box=1292,775,1437,829 size=700x261
2026-12-03 15:03:34 UTC  CROP  P10 P10_c01.jpg scan_box=579,1089,709,1148 size=700x318
2026-12-03 15:03:34 UTC  CROP  P12 P12_c01.jpg scan_box=661,1236,795,1303 size=700x350
2026-12-03 15:03:35 UTC  CROP  P12 P12_c02.jpg scan_box=1073,1197,1175,1265 size=700x467
2026-12-03 15:03:35 UTC  CROP  P27 P27_c01.jpg scan_box=787,1766,1350,1855 size=700x111
2026-12-03 15:03:35 UTC  CROP  P28 P28_c01.jpg scan_box=658,1861,1445,1939 size=700x69
2026-12-03 15:03:35 UTC  CROP  P31 P31_c01.jpg scan_box=11,1598,303,2057 size=445x700 on=page.jpg
2026-12-03 15:04:24 UTC  READINGS  places=10 letters=10 seen_sha256=694339e14caf65f6de7607944595dc96f5ccdfc6581bde9c7ea813154f7cde0a
2026-12-03 15:05:05 UTC  CROP  P02 P02_c03.jpg scan_box=563,1680,793,1758 size=700x237 on=G05
2026-12-03 15:05:05 UTC  CROP  P12 P12_c03.jpg scan_box=861,1205,1009,1276 size=700x336
2026-12-03 15:06:03 UTC  APPLY-STOPPED  row P31: confidence is ''; write high, medium or low.
2026-12-03 15:06:08 UTC  APPLY  places=10 changed=6 page_sha256=cfb4d18bf6ae163b78e965ee213314a4508691cb412954a7c9523a9743c3b1e2 answers_sha256=27a960ba7abc720c06db48395ae56447be90fc4a1d7aa5586fd22995765266fb unknown_commands=0
2026-12-03 15:06:08 UTC  DONE  all conditions hold
```
