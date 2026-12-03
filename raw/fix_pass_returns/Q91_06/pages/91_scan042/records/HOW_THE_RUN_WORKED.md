# How the run worked: Q91_06_91_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_06_91_042

Page: cote 91, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 08:46:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:39:56 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=23
2026-12-03 08:41:02 UTC  CROP  P02 P02_c01.jpg scan_box=998,74,1206,156 size=700x276
2026-12-03 08:41:02 UTC  CROP  P04 P04_c01.jpg scan_box=1113,280,1327,363 size=700x271
2026-12-03 08:41:03 UTC  CROP  P05 P05_c01.jpg scan_box=1322,386,1409,483 size=628x700
2026-12-03 08:41:03 UTC  CROP  P06 P06_c01.jpg scan_box=702,500,866,588 size=700x376
2026-12-03 08:41:03 UTC  CROP  P07 P07_c01.jpg scan_box=779,596,1071,696 size=700x240
2026-12-03 08:41:03 UTC  CROP  P08 P08_c01.jpg scan_box=1299,610,1539,698 size=700x257
2026-12-03 08:41:03 UTC  CROP  P09 P09_c01.jpg scan_box=445,717,586,825 size=700x536
2026-12-03 08:41:03 UTC  CROP  P11 P11_c01.jpg scan_box=348,845,605,937 size=700x251
2026-12-03 08:41:03 UTC  CROP  P12 P12_c01.jpg scan_box=853,853,1036,926 size=700x279
2026-12-03 08:41:04 UTC  CROP  P14 P14_c01.jpg scan_box=352,1134,815,1201 size=700x101
2026-12-03 08:41:04 UTC  CROP  P15 P15_c01.jpg scan_box=391,1387,1291,1511 size=700x96
2026-12-03 08:41:04 UTC  CROP  P16 P16_c01.jpg scan_box=863,1480,999,1565 size=700x438
2026-12-03 08:41:04 UTC  CROP  P19 P19_c01.jpg scan_box=1151,1741,1586,1841 size=700x161
2026-12-03 08:41:04 UTC  CROP  P21 P21_c01.jpg scan_box=496,1997,780,2086 size=700x219
2026-12-03 08:41:04 UTC  CROP  P23 P23_c01.jpg scan_box=1175,1996,1520,2084 size=700x179
2026-12-03 08:42:03 UTC  CROP  P01 P01_c01.jpg scan_box=270,41,452,139 size=700x377
2026-12-03 08:42:03 UTC  CROP  P09 P09_c02.jpg scan_box=333,720,587,815 size=700x262
2026-12-03 08:42:03 UTC  CROP  P15 P15_c02.jpg scan_box=397,1274,724,1370 size=700x206
2026-12-03 08:42:40 UTC  READINGS  places=18 letters=35 seen_sha256=b3aea2bcde6442ae90fbefdf2d4d37e77a01774ecd1b3fc2f99754d6c0cca1a8
2026-12-03 08:44:20 UTC  CROP  P11 P11_c02.jpg scan_box=607,845,841,943 size=700x293
2026-12-03 08:44:20 UTC  CROP  P05 P05_c02.jpg scan_box=1196,395,1319,470 size=700x427
2026-12-03 08:44:20 UTC  CROP  X01 X01_c01.jpg scan_box=487,1919,564,2002 size=649x700 on=G04
2026-12-03 08:46:16 UTC  APPLY  places=18 changed=9 page_sha256=d02c8742d8d8036cfc65162a3b4c3f58d956ed0660807de24d07aeb6a75b4ce0 answers_sha256=2d5c7a2c797c6da941ccd5283b54f6e34fbcecb96a63ce36d07a7f54e3b0d46c unknown_commands=0
2026-12-03 08:46:16 UTC  DONE  all conditions hold
```
