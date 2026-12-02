# How the run worked: Q84_19_84_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_19_84_105

Page: cote 84, scan 105. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:51:59 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=24
2026-12-02 11:53:28 UTC  CROP  P02 P02_c01.jpg scan_box=1081,72,1202,141 size=700x399
2026-12-02 11:53:28 UTC  CROP  P05 P05_c01.jpg scan_box=429,235,743,332 size=700x216
2026-12-02 11:53:28 UTC  CROP  P06 P06_c01.jpg scan_box=725,299,942,403 size=700x335
2026-12-02 11:53:28 UTC  CROP  P08 P08_c01.jpg scan_box=742,540,979,632 size=700x272
2026-12-02 11:53:28 UTC  CROP  P11 P11_c01.jpg scan_box=859,631,1225,710 size=700x151
2026-12-02 11:53:29 UTC  CROP  P12 P12_c01.jpg scan_box=897,694,1096,795 size=700x355
2026-12-02 11:53:29 UTC  CROP  P13 P13_c01.jpg scan_box=631,869,1130,984 size=700x161 on=M01
2026-12-02 11:53:29 UTC  CROP  P14 P14_c01.jpg scan_box=1118,1100,1561,1197 size=700x153
2026-12-02 11:53:29 UTC  CROP  P16 P16_c01.jpg scan_box=521,1396,729,1479 size=700x279
2026-12-02 11:53:29 UTC  CROP  P17 P17_c01.jpg scan_box=640,1509,752,1570 size=700x381
2026-12-02 11:53:30 UTC  CROP  P18 P18_c01.jpg scan_box=633,1557,933,1683 size=700x294
2026-12-02 11:53:30 UTC  CROP  P19 P19_c01.jpg scan_box=1185,1513,1640,1658 size=700x223
2026-12-02 11:53:30 UTC  CROP  P25 P25_c01.jpg scan_box=48,970,375,1216 size=700x527 on=G03
2026-12-02 11:53:30 UTC  CROP  P25 P25_c02.jpg scan_box=438,672,799,957 size=700x553
2026-12-02 11:53:30 UTC  CROP  P25 P25_c03.jpg scan_box=34,1021,454,1375 size=700x590 on=G03
2026-12-02 11:53:31 UTC  CROP  P26 P26_c01.jpg scan_box=0,1569,444,2010 size=700x695 on=page.jpg
2026-12-02 11:53:31 UTC  CROP  P26 P26_c02.jpg scan_box=252,1405,632,1705 size=700x553 on=page.jpg
2026-12-02 11:55:52 UTC  CROP  P19 P19_c02.jpg scan_box=1539,1515,1638,1613 size=700x693
2026-12-02 11:55:52 UTC  CROP  P16 P16_c02.jpg scan_box=421,1396,729,1497 size=700x230
2026-12-02 11:55:52 UTC  CROP  P25 P25_c04.jpg scan_box=260,665,490,816 size=700x460 on=M01
2026-12-02 11:57:41 UTC  READINGS  places=14 letters=27 seen_sha256=d556879cc8ebc559553890d9f5fd9234b51fdc0475030537e493ec84a24ad8d3
2026-12-02 12:01:47 UTC  APPLY  places=14 changed=11 page_sha256=331350762ada5d2c5514ec208051a7fe905daa6bb8b6bb96643c27fcd218f8cd answers_sha256=48b9b8b1e702ba4e26e8375cf19a1ecf83329271c302d4bb7d42beeab80233b8 unknown_commands=0
2026-12-02 12:01:47 UTC  DONE  all conditions hold
2026-12-02 12:17:45 UTC  DONE  all conditions hold
```
