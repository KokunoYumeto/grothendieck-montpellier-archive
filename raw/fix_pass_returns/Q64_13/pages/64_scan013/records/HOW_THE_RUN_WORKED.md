# How the run worked: Q64_13_64_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_13_64_013

Page: cote 64, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 14:19:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:13:19 UTC  PLACES  places=20 pictures=7 his=0 placed_by_map=24
2026-12-03 14:14:28 UTC  CROP  P02 P02_c01.jpg scan_box=505,161,693,240 size=700x294
2026-12-03 14:14:29 UTC  CROP  P05 P05_c01.jpg scan_box=783,403,1033,481 size=700x218
2026-12-03 14:14:29 UTC  CROP  P05 P05_c02.jpg scan_box=1291,402,1670,497 size=700x175
2026-12-03 14:14:29 UTC  CROP  P10 P10_c01.jpg scan_box=271,1045,360,1107 size=700x488
2026-12-03 14:14:29 UTC  CROP  P11 P11_c01.jpg scan_box=900,982,1150,1051 size=700x193
2026-12-03 14:14:29 UTC  CROP  P13 P13_c01.jpg scan_box=925,1082,1093,1176 size=700x392
2026-12-03 14:14:29 UTC  CROP  P14 P14_c01.jpg scan_box=803,1168,1125,1235 size=700x146
2026-12-03 14:14:30 UTC  CROP  P15 P15_c01.jpg scan_box=260,1292,671,1369 size=700x131
2026-12-03 14:14:30 UTC  CROP  P16 P16_c01.jpg scan_box=1234,1202,1629,1301 size=700x175
2026-12-03 14:14:30 UTC  CROP  P17 P17_c01.jpg scan_box=386,1489,531,1584 size=700x459
2026-12-03 14:14:30 UTC  CROP  P19 P19_c01.jpg scan_box=548,1699,866,1812 size=700x249
2026-12-03 14:14:30 UTC  CROP  P21 P21_c01.jpg scan_box=931,1778,1024,1852 size=700x557
2026-12-03 14:14:30 UTC  CROP  P23 P23_c01.jpg scan_box=1132,1931,1329,1997 size=700x235
2026-12-03 14:14:30 UTC  CROP  P24 P24_c01.jpg scan_box=972,2190,1660,2354 size=700x167 on=page.jpg
2026-12-03 14:14:31 UTC  CROP  P25 P25_c01.jpg scan_box=216,2058,432,2358 size=504x700 on=page.jpg
2026-12-03 14:14:31 UTC  CROP  P26 P26_c01.jpg scan_box=512,2070,816,2342 size=700x626 on=page.jpg
2026-12-03 14:15:15 UTC  CROP  P24 P24_c02.jpg scan_box=888,2275,977,2334 size=700x464 on=G07
2026-12-03 14:15:15 UTC  CROP  P23 P23_c02.jpg scan_box=1016,1929,1315,1994 size=700x152 on=G06
2026-12-03 14:15:15 UTC  CROP  P01 P01_c01.jpg scan_box=966,79,1095,139 size=700x326
2026-12-03 14:15:16 UTC  CROP  P03 P03_c01.jpg scan_box=691,237,772,301 size=700x553
2026-12-03 14:15:16 UTC  CROP  P21 P21_c02.jpg scan_box=618,1777,1053,1873 size=700x154 on=G06
2026-12-03 14:16:31 UTC  READINGS  places=20 letters=40 seen_sha256=ac38afc3f07810d5493ee8735b28f9c9fd9fe6f966841b311d065ed62dba6721
2026-12-03 14:18:22 UTC  CROP  P05 P05_c03.jpg scan_box=1339,419,1414,482 size=700x588
2026-12-03 14:19:54 UTC  APPLY  places=20 changed=7 page_sha256=51e73b85500185dfb301ba9caf238adfb5b89b46d04100aa67a86a696dfab464 answers_sha256=cc55e12aa5a51b406d19212a08683b96b95ac6aac05c5e6f126d411645fbceb9 unknown_commands=0
2026-12-03 14:19:54 UTC  DONE  all conditions hold
```
