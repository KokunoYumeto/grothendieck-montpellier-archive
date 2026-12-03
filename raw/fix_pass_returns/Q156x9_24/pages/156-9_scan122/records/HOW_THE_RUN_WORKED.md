# How the run worked: Q156x9_24_156-9_122

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_24_156-9_122

Page: cote 156-9, scan 122. Written by tools/done.py from out/progress.log, 2026-12-03 15:09:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:03:29 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=20
2026-12-03 15:04:36 UTC  CROP  P01 P01_c01.jpg scan_box=266,135,411,210 size=700x362
2026-12-03 15:04:36 UTC  CROP  P02 P02_c01.jpg scan_box=1205,140,1419,208 size=700x222
2026-12-03 15:04:36 UTC  CROP  P03 P03_c01.jpg scan_box=465,265,655,366 size=700x372
2026-12-03 15:04:36 UTC  CROP  P06 P06_c01.jpg scan_box=1333,486,1407,551 size=700x615
2026-12-03 15:04:36 UTC  CROP  P07 P07_c01.jpg scan_box=661,712,848,851 size=700x520
2026-12-03 15:04:37 UTC  CROP  P08 P08_c01.jpg scan_box=651,1148,1164,1283 size=700x184
2026-12-03 15:04:37 UTC  CROP  P09 P09_c01.jpg scan_box=302,1422,618,1540 size=700x261
2026-12-03 15:04:37 UTC  CROP  P11 P11_c01.jpg scan_box=432,1578,737,1669 size=700x209
2026-12-03 15:04:37 UTC  CROP  P12 P12_c01.jpg scan_box=854,1624,935,1693 size=700x596
2026-12-03 15:04:37 UTC  CROP  P12 P12_c02.jpg scan_box=950,1626,1111,1687 size=700x265
2026-12-03 15:04:38 UTC  CROP  P13 P13_c01.jpg scan_box=578,1710,1097,1836 size=700x170
2026-12-03 15:04:38 UTC  CROP  P14 P14_c01.jpg scan_box=1434,1686,1545,1795 size=700x687
2026-12-03 15:04:38 UTC  CROP  P16 P16_c01.jpg scan_box=1013,1888,1668,2039 size=700x161
2026-12-03 15:04:38 UTC  CROP  P17 P17_c01.jpg scan_box=699,2079,1178,2197 size=700x172
2026-12-03 15:04:38 UTC  CROP  P17 P17_c02.jpg scan_box=1173,2054,1575,2180 size=700x219
2026-12-03 15:04:39 UTC  CROP  P18 P18_c01.jpg scan_box=565,2212,655,2264 size=700x404
2026-12-03 15:04:39 UTC  CROP  P20 P20_c01.jpg scan_box=939,2248,1564,2345 size=700x109
2026-12-03 15:05:46 UTC  READINGS  places=15 letters=25 seen_sha256=19baa628a4cec40d1bad35572c44272c214789f8afedc11ae95ef61543a8dd7d
2026-12-03 15:07:52 UTC  CROP  P03 P03_c02.jpg scan_box=527,235,661,349 size=700x596
2026-12-03 15:07:52 UTC  CROP  P20 P20_c02.jpg scan_box=837,2248,1234,2346 size=700x173
2026-12-03 15:09:55 UTC  APPLY  places=15 changed=11 page_sha256=5d9c889ab47ad321208dcb0c07aa5128cf729d0ff37a1168d654df657f19362d answers_sha256=dd595316b04c08097b52848645fa2c59a20cef4df95e956676ca441f83c814cc unknown_commands=0
2026-12-03 15:09:55 UTC  DONE  all conditions hold
```
