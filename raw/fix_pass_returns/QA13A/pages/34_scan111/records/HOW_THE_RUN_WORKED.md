# How the run worked: QA13A_34_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA13A_34_111

Page: cote 34, scan 111. Written by tools/done.py from out/progress.log, 2026-12-01 12:50:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 12:42:20 UTC  PLACES  places=7 pictures=1 his=0 placed_by_map=7
2026-12-01 12:42:40 UTC  CROP  P01 P01_c01.jpg scan_box=157,57,340,131 size=700x283
2026-12-01 12:42:40 UTC  CROP  P01 P01_c02.jpg scan_box=449,51,897,147 size=700x150
2026-12-01 12:42:40 UTC  CROP  P01 P01_c03.jpg scan_box=880,33,1165,134 size=700x248
2026-12-01 12:42:40 UTC  CROP  P01 P01_c04.jpg scan_box=1169,49,1472,144 size=700x219
2026-12-01 12:42:41 UTC  CROP  P01 P01_c05.jpg scan_box=1465,44,1684,161 size=700x374
2026-12-01 12:42:41 UTC  CROP  P02 P02_c01.jpg scan_box=561,145,701,226 size=700x405
2026-12-01 12:42:41 UTC  CROP  P03 P03_c01.jpg scan_box=1048,140,1245,227 size=700x309
2026-12-01 12:42:41 UTC  CROP  P04 P04_c01.jpg scan_box=1369,140,1657,243 size=700x250
2026-12-01 12:42:55 UTC  CROP  P05 P05_c01.jpg scan_box=1057,315,1393,389 size=700x154
2026-12-01 12:42:55 UTC  CROP  P06 P06_c01.jpg scan_box=270,406,523,509 size=700x285
2026-12-01 12:42:55 UTC  CROP  P07 P07_c01.jpg scan_box=644,391,807,500 size=700x468
2026-12-01 12:42:55 UTC  CROP  P07 P07_c02.jpg scan_box=796,389,1108,507 size=700x265
2026-12-01 12:42:55 UTC  CROP  P01 P01_c06.jpg scan_box=1601,61,1681,173 size=500x700
2026-12-01 12:42:56 UTC  CROP  P02 P02_c02.jpg scan_box=554,150,634,219 size=700x604
2026-12-01 12:42:56 UTC  CROP  P02 P02_c03.jpg scan_box=628,150,686,222 size=564x700
2026-12-01 12:42:56 UTC  CROP  P03 P03_c02.jpg scan_box=1089,155,1137,209 size=622x700
2026-12-01 12:42:56 UTC  CROP  P04 P04_c02.jpg scan_box=1402,161,1439,212 size=508x700
2026-12-01 12:43:15 UTC  CROP  P06 P06_c02.jpg scan_box=339,422,442,497 size=700x510
2026-12-01 12:43:15 UTC  CROP  P05 P05_c02.jpg scan_box=1062,328,1164,383 size=700x377
2026-12-01 12:43:16 UTC  CROP  P05 P05_c03.jpg scan_box=1190,324,1374,380 size=700x213
2026-12-01 12:43:16 UTC  CROP  P01 P01_c07.jpg scan_box=874,39,944,102 size=700x630
2026-12-01 12:43:38 UTC  READINGS  places=7 letters=11 seen_sha256=210cc192b307498d81f7ef3dbdbc894d5c9992f980550bf71206c4645302014e
2026-12-01 12:44:22 UTC  APPLY  places=7 changed=4 page_sha256=2ea9a9d09001bcf7f4761cca8384c9d2b1d84d4dc18d6a62caf76da3705715d1 answers_sha256=21f16a3b5497aa3ffb389afb43d2a484b496c9bf83d4676c676de45c96fd1833 unknown_commands=0
2026-12-01 12:44:33 UTC  DONE  all conditions hold
2026-12-01 12:44:42 UTC  DONE  all conditions hold
2026-12-01 12:49:54 UTC  APPLY  places=7 changed=4 page_sha256=2ea9a9d09001bcf7f4761cca8384c9d2b1d84d4dc18d6a62caf76da3705715d1 answers_sha256=a64e93fcc3da0914a092c199b7f6b47061e8325d292458ce33818ed0dc3ecff7 unknown_commands=0
2026-12-01 12:49:54 UTC  DONE  all conditions hold
2026-12-01 12:50:12 UTC  DONE  all conditions hold
```
