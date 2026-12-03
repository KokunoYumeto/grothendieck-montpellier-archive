# How the run worked: Q156x7_14_156-7_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_14_156-7_075

Page: cote 156-7, scan 75. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 5 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:47:22 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=23
2026-12-03 14:48:44 UTC  CROP  P01 P01_c01.jpg scan_box=297,215,403,284 size=700x456
2026-12-03 14:48:44 UTC  CROP  P01 P01_c02.jpg scan_box=582,191,768,267 size=700x286
2026-12-03 14:48:44 UTC  CROP  P02 P02_c01.jpg scan_box=793,229,984,350 size=700x443
2026-12-03 14:48:45 UTC  CROP  P02 P02_c02.jpg scan_box=930,274,1038,360 size=700x557
2026-12-03 14:48:45 UTC  CROP  P03 P03_c01.jpg scan_box=1223,384,1419,455 size=700x254
2026-12-03 14:48:45 UTC  CROP  P04 P04_c01.jpg scan_box=587,536,757,606 size=700x288
2026-12-03 14:48:45 UTC  CROP  P06 P06_c01.jpg scan_box=1347,516,1485,584 size=700x345
2026-12-03 14:48:46 UTC  CROP  P07 P07_c01.jpg scan_box=336,650,632,732 size=700x194
2026-12-03 14:48:47 UTC  CROP  P08 P08_c01.jpg scan_box=1469,584,1625,637 size=700x238
2026-12-03 14:48:47 UTC  CROP  P09 P09_c01.jpg scan_box=628,707,822,779 size=700x260
2026-12-03 14:48:47 UTC  CROP  P11 P11_c01.jpg scan_box=702,953,1202,1083 size=700x182
2026-12-03 14:48:47 UTC  CROP  P13 P13_c01.jpg scan_box=1467,1253,1640,1355 size=700x413
2026-12-03 14:48:48 UTC  CROP  P14 P14_c01.jpg scan_box=317,1504,710,1616 size=700x199
2026-12-03 14:48:48 UTC  CROP  P15 P15_c01.jpg scan_box=379,1603,594,1714 size=700x361
2026-12-03 14:48:48 UTC  CROP  P17 P17_c01.jpg scan_box=1360,1730,1610,1825 size=700x266
2026-12-03 14:48:49 UTC  CROP  P18 P18_c01.jpg scan_box=983,1973,1310,2075 size=700x218
2026-12-03 14:48:49 UTC  CROP  P19 P19_c01.jpg scan_box=658,2087,969,2165 size=700x176
2026-12-03 14:48:50 UTC  CROP  P21 P21_c01.jpg scan_box=379,2179,590,2241 size=700x206
2026-12-03 14:48:50 UTC  CROP  P22 P22_c01.jpg scan_box=978,2112,1346,2220 size=700x205
2026-12-03 14:48:50 UTC  CROP  P23 P23_c01.jpg scan_box=1086,2173,1458,2315 size=700x267
2026-12-03 14:49:40 UTC  CROP  P24 P24_c01.jpg scan_box=15,677,371,1236 size=446x700 on=page.jpg
2026-12-03 14:49:40 UTC  CROP  P01 P01_c03.jpg scan_box=973,181,1125,269 size=700x405
2026-12-03 14:49:41 UTC  CROP  P02 P02_c03.jpg scan_box=664,259,794,377 size=700x635
2026-12-03 14:49:41 UTC  CROP  P05 P05_c01.jpg scan_box=893,467,1207,554 size=700x194 on=G01
2026-12-03 14:49:41 UTC  CROP  P23 P23_c02.jpg scan_box=612,2228,906,2333 size=700x250
2026-12-03 14:49:41 UTC  CROP  P02 P02_c04.jpg scan_box=428,271,659,345 size=700x224
2026-12-03 14:51:21 UTC  READINGS  places=23 letters=46 seen_sha256=0426325fafa380d2e615e07d04085e18ac688b20d55717fe35e1e911c25cdd0b
2026-12-03 14:52:42 UTC  CROP  P24 P24_c02.jpg scan_box=138,917,291,1051 size=700x613 on=M01
2026-12-03 14:53:00 UTC  CROP  P24 P24_c03.jpg scan_box=227,781,343,913 size=615x700 on=page.jpg
2026-12-03 14:55:32 UTC  APPLY  places=23 changed=15 page_sha256=4a23900396b54f53a313eb9b76ee63f86d122248c0740871c727cc2eecf9e270 answers_sha256=ed51c55d20bcbd83ae2159001052d941ec93a4e3f05c7b982b26dcedf3b041f3 unknown_commands=0
2026-12-03 14:55:32 UTC  DONE  all conditions hold
2026-12-03 15:21:51 UTC  APPLY  places=23 changed=15 page_sha256=3ff7115f7f3e1362bc794a32c786ba783dbf44d655790b6287bd13e5d3d02d45 answers_sha256=6eb06e820de38d4a31f4f8975d096ba259c370ffe93df35b7f9051cb6d22bdab unknown_commands=0
2026-12-03 15:21:51 UTC  DONE  all conditions hold
2026-12-03 15:31:43 UTC  DONE  all conditions hold
```
