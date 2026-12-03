# How the run worked: Q156x7_12_156-7_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_12_156-7_065

Page: cote 156-7, scan 65. Written by tools/done.py from out/progress.log, 2026-12-03 14:53:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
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
| INK | 4 |
| PAGE | 5 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:46:57 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=20
2026-12-03 14:48:43 UTC  CROP  P01 P01_c01.jpg scan_box=674,84,751,148 size=700x582
2026-12-03 14:48:43 UTC  CROP  P02 P02_c01.jpg scan_box=1435,239,1541,312 size=700x482
2026-12-03 14:48:43 UTC  CROP  P03 P03_c01.jpg scan_box=713,333,921,437 size=700x350
2026-12-03 14:48:44 UTC  CROP  P03 P03_c02.jpg scan_box=1093,308,1183,408 size=630x700
2026-12-03 14:48:44 UTC  CROP  P04 P04_c01.jpg scan_box=383,770,473,826 size=700x436
2026-12-03 14:48:44 UTC  CROP  P05 P05_c01.jpg scan_box=1064,727,1324,799 size=700x194
2026-12-03 14:48:45 UTC  CROP  P06 P06_c01.jpg scan_box=1480,718,1596,784 size=700x398
2026-12-03 14:48:45 UTC  CROP  P07 P07_c01.jpg scan_box=567,814,996,915 size=700x165
2026-12-03 14:48:45 UTC  CROP  P08 P08_c01.jpg scan_box=609,1048,899,1120 size=700x174
2026-12-03 14:48:45 UTC  CROP  P09 P09_c01.jpg scan_box=1037,1010,1375,1101 size=700x188
2026-12-03 14:48:46 UTC  CROP  P10 P10_c01.jpg scan_box=1303,1106,1393,1186 size=700x622
2026-12-03 14:48:47 UTC  CROP  P11 P11_c01.jpg scan_box=1484,1107,1594,1183 size=700x484
2026-12-03 14:48:47 UTC  CROP  P13 P13_c01.jpg scan_box=1351,1202,1476,1273 size=700x398
2026-12-03 14:48:47 UTC  CROP  P15 P15_c01.jpg scan_box=1440,1295,1569,1375 size=700x434
2026-12-03 14:48:47 UTC  CROP  P16 P16_c01.jpg scan_box=1402,1423,1533,1489 size=700x353
2026-12-03 14:48:48 UTC  CROP  P17 P17_c01.jpg scan_box=981,1631,1144,1759 size=700x550
2026-12-03 14:48:48 UTC  CROP  P17 P17_c02.jpg scan_box=592,1656,770,1760 size=700x409
2026-12-03 14:48:48 UTC  CROP  P18 P18_c01.jpg scan_box=698,1921,766,1979 size=700x597
2026-12-03 14:48:49 UTC  CROP  P20 P20_c01.jpg scan_box=274,2100,406,2183 size=700x440
2026-12-03 14:48:49 UTC  CROP  P22 P22_c01.jpg scan_box=23,1574,447,1945 size=700x612 on=page.jpg
2026-12-03 14:48:50 UTC  CROP  P22 P22_c02.jpg scan_box=15,1837,431,2264 size=682x700 on=page.jpg
2026-12-03 14:50:27 UTC  READINGS  places=18 letters=34 seen_sha256=465886e5514153c7bb1104fe9c1f2edb325a874915d4e48aa604b524cd75e812
2026-12-03 14:51:49 UTC  CROP  P22 P22_c03.jpg scan_box=103,1482,307,1694 size=674x700 on=page.jpg
2026-12-03 14:53:12 UTC  APPLY  places=18 changed=8 page_sha256=c41f0bbbf0a836f20752dd27326c0cddb29e2bee90a69b4245f5945eb1289a00 answers_sha256=bd6fd6443fab95ba34154a09e35cd4c4f82d9af108f1bd2f9ae794670e44eabe unknown_commands=0
2026-12-03 14:53:12 UTC  DONE  all conditions hold
```
