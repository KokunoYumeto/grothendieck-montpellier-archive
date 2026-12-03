# How the run worked: Q156x7_07_156-7_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_07_156-7_043

Page: cote 156-7, scan 43. Written by tools/done.py from out/progress.log, 2026-12-03 12:09:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 11 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: P02 (none (G01 x1.00)).

## The log

```
2026-12-03 12:03:34 UTC  PLACES  places=20 pictures=8 his=0 placed_by_map=16
2026-12-03 12:04:51 UTC  CROP  P01 P01_c01.jpg scan_box=573,184,1170,266 size=700x96
2026-12-03 12:04:51 UTC  CROP  P03 P03_c01.jpg scan_box=267,357,383,434 size=700x465
2026-12-03 12:04:52 UTC  CROP  P04 P04_c01.jpg scan_box=823,409,897,537 size=405x700
2026-12-03 12:04:52 UTC  CROP  P04 P04_c02.jpg scan_box=565,551,765,623 size=700x252
2026-12-03 12:04:52 UTC  CROP  P05 P05_c01.jpg scan_box=1031,684,1320,777 size=700x225 on=G02
2026-12-03 12:04:52 UTC  CROP  P05 P05_c02.jpg scan_box=1110,859,1320,935 size=700x253
2026-12-03 12:04:52 UTC  CROP  P06 P06_c01.jpg scan_box=452,947,667,1037 size=700x293
2026-12-03 12:04:52 UTC  CROP  P07 P07_c01.jpg scan_box=466,1048,702,1127 size=700x234
2026-12-03 12:04:52 UTC  CROP  P07 P07_c02.jpg scan_box=1046,1024,1504,1121 size=700x148
2026-12-03 12:04:53 UTC  CROP  P08 P08_c01.jpg scan_box=808,1108,1497,1189 size=700x82
2026-12-03 12:04:53 UTC  CROP  P09 P09_c01.jpg scan_box=276,1216,464,1309 size=700x346
2026-12-03 12:04:53 UTC  CROP  P09 P09_c02.jpg scan_box=1155,1428,1372,1518 size=700x290
2026-12-03 12:04:53 UTC  CROP  P10 P10_c01.jpg scan_box=537,1541,749,1680 size=700x459
2026-12-03 12:04:53 UTC  CROP  P11 P11_c01.jpg scan_box=1448,1530,1597,1639 size=700x512
2026-12-03 12:04:53 UTC  CROP  P12 P12_c01.jpg scan_box=971,1631,1086,1751 size=671x700
2026-12-03 12:04:53 UTC  CROP  P14 P14_c01.jpg scan_box=706,1814,793,1880 size=700x531
2026-12-03 12:04:54 UTC  CROP  P15 P15_c01.jpg scan_box=314,1979,432,2070 size=700x540
2026-12-03 12:04:54 UTC  CROP  P16 P16_c01.jpg scan_box=384,2071,619,2139 size=700x203
2026-12-03 12:04:54 UTC  CROP  P16 P16_c02.jpg scan_box=1341,2184,1550,2270 size=700x288
2026-12-03 12:04:54 UTC  CROP  P17 P17_c01.jpg scan_box=19,287,347,530 size=700x519 on=page.jpg
2026-12-03 12:04:54 UTC  CROP  P18 P18_c01.jpg scan_box=19,661,327,937 size=700x627 on=page.jpg
2026-12-03 12:04:54 UTC  CROP  P20 P20_c01.jpg scan_box=23,447,247,756 size=507x700 on=M01
2026-12-03 12:04:54 UTC  CROP  P23 P23_c01.jpg scan_box=27,1132,395,1355 size=700x424 on=page.jpg
2026-12-03 12:04:55 UTC  CROP  P24 P24_c01.jpg scan_box=11,1331,451,1674 size=700x546 on=page.jpg
2026-12-03 12:05:54 UTC  CROP  P24 P24_c02.jpg scan_box=11,1299,518,1746 size=700x617 on=page.jpg
2026-12-03 12:06:41 UTC  READINGS  places=20 letters=39 seen_sha256=d684aa72b053c99160d356455894dbda16dda0bcbba9d5a66163337b5b46c016
2026-12-03 12:07:49 UTC  CROP  P05 P05_c03.jpg scan_box=607,820,693,897 size=700x627
2026-12-03 12:09:56 UTC  APPLY  places=20 changed=13 page_sha256=d7b06946fb5c705bac79c057b5f04d3305f6e8e368103ba792862c74f025f7b7 answers_sha256=b68efb707d35fa04aa6e20055c9a54650a6ee51774de2d10c0b22e59a3b9bfc1 unknown_commands=0
2026-12-03 12:09:56 UTC  DONE  all conditions hold
```
