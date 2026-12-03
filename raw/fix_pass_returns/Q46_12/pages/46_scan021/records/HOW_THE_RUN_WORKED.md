# How the run worked: Q46_12_46_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_12_46_021

Page: cote 46, scan 21. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:05 UTC.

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
| a letter | 6 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:59:42 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=19
2026-12-03 17:00:49 UTC  CROP  P05 P05_c01.jpg scan_box=855,299,1069,409 size=700x360
2026-12-03 17:00:49 UTC  CROP  P06 P06_c01.jpg scan_box=1201,860,1463,939 size=700x211
2026-12-03 17:00:50 UTC  CROP  P07 P07_c01.jpg scan_box=547,962,807,1035 size=700x197
2026-12-03 17:00:50 UTC  CROP  P08 P08_c01.jpg scan_box=1082,913,1607,1034 size=700x161
2026-12-03 17:00:50 UTC  CROP  P12 P12_c01.jpg scan_box=1027,1335,1272,1432 size=700x277
2026-12-03 17:00:50 UTC  CROP  P15 P15_c01.jpg scan_box=210,1573,490,1656 size=700x208
2026-12-03 17:00:50 UTC  CROP  P16 P16_c01.jpg scan_box=660,1629,866,1738 size=700x370
2026-12-03 17:00:51 UTC  CROP  P16 P16_c02.jpg scan_box=1027,1629,1396,1741 size=700x212
2026-12-03 17:00:51 UTC  CROP  P17 P17_c01.jpg scan_box=1067,1733,1671,1811 size=700x90
2026-12-03 17:00:51 UTC  CROP  P18 P18_c01.jpg scan_box=248,1817,670,1891 size=700x123
2026-12-03 17:00:51 UTC  CROP  P19 P19_c01.jpg scan_box=1171,1820,1294,1881 size=700x347
2026-12-03 17:00:52 UTC  CROP  X01 X01_c01.jpg scan_box=1189,24,1360,90 size=700x270 on=G01
2026-12-03 17:01:51 UTC  READINGS  places=10 letters=20 seen_sha256=b82fc0e47872a150b0943088af04feb5a4235174cc55696ae4e99fa307ff6139
2026-12-03 17:02:39 UTC  CROP  P12 P12_c02.jpg scan_box=696,1346,1035,1432 size=700x178
2026-12-03 17:02:39 UTC  CROP  P16 P16_c03.jpg scan_box=1072,1675,1120,1738 size=533x700
2026-12-03 17:04:08 UTC  APPLY  places=10 changed=3 page_sha256=1f8aa3bf46ff91be704b0e8d15f93cb50cfdbf59839c57ccc5347490dada68d3 answers_sha256=f516a4f749ce6533dcb53c650738eedf99ebd88b0bdfe0068de5f23f7aafab32 unknown_commands=0
2026-12-03 17:04:08 UTC  DONE  all conditions hold
2026-12-03 17:18:05 UTC  DONE  all conditions hold
```
