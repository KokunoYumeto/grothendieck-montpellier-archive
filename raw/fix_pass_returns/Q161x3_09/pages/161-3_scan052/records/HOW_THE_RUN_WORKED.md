# How the run worked: Q161x3_09_161-3_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_09_161-3_052

Page: cote 161-3, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:13:03 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=19
2026-12-02 09:14:16 UTC  CROP  P01 P01_c01.jpg scan_box=279,76,455,133 size=700x227 on=G01
2026-12-02 09:14:16 UTC  CROP  P02 P02_c01.jpg scan_box=564,50,730,143 size=700x392 on=G01
2026-12-02 09:14:16 UTC  CROP  P03 P03_c01.jpg scan_box=1465,76,1702,143 size=700x198 on=G01
2026-12-02 09:14:16 UTC  CROP  P05 P05_c01.jpg scan_box=785,130,1025,234 size=700x303 on=G01
2026-12-02 09:14:16 UTC  CROP  P05 P05_c02.jpg scan_box=1515,153,1705,229 size=700x280 on=G01
2026-12-02 09:14:16 UTC  CROP  P06 P06_c01.jpg scan_box=548,358,790,455 size=700x281 on=G01
2026-12-02 09:14:17 UTC  CROP  P06 P06_c02.jpg scan_box=793,358,1124,454 size=700x203 on=G01
2026-12-02 09:14:17 UTC  CROP  P07 P07_c01.jpg scan_box=179,570,481,643 size=700x169 on=G01
2026-12-02 09:14:17 UTC  CROP  P09 P09_c01.jpg scan_box=678,513,809,625 size=700x598 on=G01
2026-12-02 09:14:17 UTC  CROP  P11 P11_c01.jpg scan_box=713,724,964,829 size=700x293 on=G02
2026-12-02 09:14:17 UTC  CROP  P13 P13_c01.jpg scan_box=1384,704,1536,776 size=700x332 on=G02
2026-12-02 09:14:17 UTC  CROP  P14 P14_c01.jpg scan_box=1614,705,1713,779 size=700x523 on=G02
2026-12-02 09:14:18 UTC  CROP  P15 P15_c01.jpg scan_box=189,838,395,924 size=700x292 on=G02
2026-12-02 09:14:18 UTC  CROP  P16 P16_c01.jpg scan_box=1270,798,1417,883 size=700x405 on=G02
2026-12-02 09:14:18 UTC  CROP  P18 P18_c01.jpg scan_box=536,1017,872,1123 size=700x221 on=G02
2026-12-02 09:14:18 UTC  CROP  P18 P18_c02.jpg scan_box=957,1118,1310,1228 size=700x218 on=G02
2026-12-02 09:16:09 UTC  READINGS  places=14 letters=27 seen_sha256=c8c77d2c77a6c48b73e7cd08014970c2084a06f80a32e8abc8041aa54ca184fb
2026-12-02 09:18:45 UTC  APPLY  places=14 changed=5 page_sha256=94fd9e45cfafdd8840b8816b2830ab85a640758296a9b09de7c093957ac2418e answers_sha256=ecac42612a401aa2c7ea7d92f57143f0f769dbfbbe84d4a790b186234ea8755a unknown_commands=0
2026-12-02 09:18:45 UTC  DONE  all conditions hold
2026-12-02 09:40:03 UTC  DONE  all conditions hold
```
