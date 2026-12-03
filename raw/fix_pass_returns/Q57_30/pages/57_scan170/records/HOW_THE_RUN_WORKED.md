# How the run worked: Q57_30_57_170

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_30_57_170

Page: cote 57, scan 170. Written by tools/done.py from out/progress.log, 2026-12-03 14:57:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:50:22 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=30
2026-12-03 14:51:42 UTC  CROP  P01 P01_c01.jpg scan_box=279,109,930,201 size=700x99
2026-12-03 14:51:42 UTC  CROP  P03 P03_c01.jpg scan_box=1082,234,1278,303 size=700x246
2026-12-03 14:51:42 UTC  CROP  P04 P04_c01.jpg scan_box=1271,227,1501,300 size=700x222
2026-12-03 14:51:42 UTC  CROP  P06 P06_c01.jpg scan_box=304,434,436,527 size=700x493
2026-12-03 14:51:42 UTC  CROP  P07 P07_c01.jpg scan_box=621,491,959,582 size=700x188
2026-12-03 14:51:43 UTC  CROP  P09 P09_c01.jpg scan_box=878,587,1357,739 size=700x222
2026-12-03 14:51:43 UTC  CROP  P10 P10_c01.jpg scan_box=823,751,1024,820 size=700x240
2026-12-03 14:51:43 UTC  CROP  P12 P12_c01.jpg scan_box=478,1003,960,1062 size=700x86
2026-12-03 14:51:43 UTC  CROP  P13 P13_c01.jpg scan_box=1271,1257,1589,1321 size=700x141
2026-12-03 14:51:43 UTC  CROP  P14 P14_c01.jpg scan_box=381,1347,535,1408 size=700x277
2026-12-03 14:51:43 UTC  CROP  P17 P17_c01.jpg scan_box=968,1329,1172,1399 size=700x240
2026-12-03 14:51:44 UTC  CROP  P29 P29_c01.jpg scan_box=875,1976,960,2040 size=700x527
2026-12-03 14:51:44 UTC  CROP  P30 P30_c01.jpg scan_box=1221,1965,1518,2035 size=700x165
2026-12-03 14:53:29 UTC  READINGS  places=20 letters=39 seen_sha256=c090c71bacdb7c92b5a79c4cca068b9cf6b713e4cda2325a3fdcea30da11c6f2
2026-12-03 14:54:52 UTC  CROP  X01 X01_c01.jpg scan_box=1316,1099,1482,1163 size=700x270 on=G03
2026-12-03 14:54:53 UTC  CROP  P24 P24_c01.jpg scan_box=1150,1727,1408,1813 size=700x233
2026-12-03 14:54:53 UTC  CROP  P26 P26_c01.jpg scan_box=623,1810,826,1883 size=700x252
2026-12-03 14:57:14 UTC  APPLY  places=20 changed=9 page_sha256=7c3269e2b0f55ca5139b52e0fc2d14d1c7b062370ab0579e8ac5dcc01bb9fbee answers_sha256=642b2a47d95d4811f78ddbc1428b9fdfed2cd8669db232cd8281e3c2255154c1 unknown_commands=0
2026-12-03 14:57:14 UTC  DONE  all conditions hold
```
