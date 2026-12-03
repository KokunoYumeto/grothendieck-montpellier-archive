# How the run worked: Q156x6_03_156-6_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_03_156-6_047

Page: cote 156-6, scan 47. Written by tools/done.py from out/progress.log, 2026-12-03 12:09:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 3 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:03:42 UTC  PLACES  places=22 pictures=6 his=6 placed_by_map=28
2026-12-03 12:05:24 UTC  CROP  P01 P01_c01.jpg scan_box=567,167,702,229 size=700x321
2026-12-03 12:05:24 UTC  CROP  P01 P01_c02.jpg scan_box=595,246,740,313 size=700x323
2026-12-03 12:05:25 UTC  CROP  P02 P02_c01.jpg scan_box=1205,366,1530,483 size=700x252
2026-12-03 12:05:25 UTC  CROP  P03 P03_c01.jpg scan_box=584,479,801,557 size=700x252
2026-12-03 12:05:25 UTC  CROP  P03 P03_c02.jpg scan_box=1075,467,1206,560 size=700x497
2026-12-03 12:05:25 UTC  CROP  P03 P03_c03.jpg scan_box=558,668,713,789 size=700x546
2026-12-03 12:05:25 UTC  CROP  P04 P04_c01.jpg scan_box=433,806,599,918 size=700x472
2026-12-03 12:05:25 UTC  CROP  P05 P05_c01.jpg scan_box=265,950,378,1021 size=700x440
2026-12-03 12:05:26 UTC  CROP  P06 P06_c01.jpg scan_box=596,894,972,1007 size=700x210
2026-12-03 12:05:26 UTC  CROP  P07 P07_c01.jpg scan_box=1204,907,1357,989 size=700x375
2026-12-03 12:05:26 UTC  CROP  P08 P08_c01.jpg scan_box=277,1029,565,1123 size=700x228
2026-12-03 12:05:26 UTC  CROP  P09 P09_c01.jpg scan_box=265,1169,525,1286 size=700x315
2026-12-03 12:05:26 UTC  CROP  P12 P12_c01.jpg scan_box=423,1349,532,1431 size=700x527
2026-12-03 12:05:26 UTC  CROP  P14 P14_c01.jpg scan_box=284,1425,733,1569 size=700x224
2026-12-03 12:05:26 UTC  CROP  P15 P15_c01.jpg scan_box=855,1440,1068,1541 size=700x332
2026-12-03 12:05:27 UTC  CROP  P16 P16_c01.jpg scan_box=1099,1430,1465,1521 size=700x174
2026-12-03 12:05:27 UTC  CROP  P17 P17_c01.jpg scan_box=579,1549,785,1637 size=700x299
2026-12-03 12:05:27 UTC  CROP  P19 P19_c01.jpg scan_box=601,1768,888,1864 size=700x234
2026-12-03 12:05:27 UTC  CROP  P19 P19_c02.jpg scan_box=911,1743,1064,1844 size=700x462
2026-12-03 12:05:27 UTC  CROP  P23 P23_c01.jpg scan_box=1225,1939,1327,2025 size=700x590
2026-12-03 12:05:27 UTC  CROP  P24 P24_c01.jpg scan_box=528,2080,628,2135 size=700x385
2026-12-03 12:05:28 UTC  CROP  P26 P26_c01.jpg scan_box=1341,2037,1662,2097 size=700x131
2026-12-03 12:05:28 UTC  CROP  P27 P27_c01.jpg scan_box=544,2135,677,2203 size=700x358
2026-12-03 12:05:28 UTC  CROP  P29 P29_c01.jpg scan_box=192,1858,342,1966 size=700x504
2026-12-03 12:05:28 UTC  CROP  P29 P29_c02.jpg scan_box=105,1935,289,2053 size=700x449
2026-12-03 12:06:39 UTC  READINGS  places=22 letters=40 seen_sha256=efe01ee6f8cdc205f0cda949e8d5902c88276483a9ed575d7a32b7804f947468
2026-12-03 12:09:07 UTC  APPLY  places=22 changed=7 page_sha256=92b843658e65169a6dba9449ad883e1d548c6b1e89b8e30cb1052df8bfe30b85 answers_sha256=a9dbeb34625001a49bcaa1fff3b3cebc33d216db0f21f1abfbb3233055fa89d6 unknown_commands=0
2026-12-03 12:09:07 UTC  DONE  all conditions hold
```
