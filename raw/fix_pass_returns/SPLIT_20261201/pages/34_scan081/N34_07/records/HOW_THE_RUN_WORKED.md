# How the run worked: N34_07_34_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_07_34_081

Page: cote 34, scan 81. Written by tools/done.py from out/progress.log, 2026-12-01 18:25:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 17:46:26 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=13
2026-12-01 17:47:13 UTC  CROP  P04 P04_c01.jpg scan_box=472,478,952,553 size=700x109
2026-12-01 17:47:13 UTC  CROP  P05 P05_c01.jpg scan_box=830,532,1059,608 size=700x232
2026-12-01 17:47:13 UTC  CROP  P06 P06_c01.jpg scan_box=1155,647,1315,729 size=700x359
2026-12-01 17:47:13 UTC  CROP  P07 P07_c01.jpg scan_box=1423,656,1545,734 size=700x448
2026-12-01 17:47:14 UTC  CROP  P08 P08_c01.jpg scan_box=688,737,773,805 size=700x560
2026-12-01 17:47:14 UTC  CROP  P10 P10_c01.jpg scan_box=512,946,819,1028 size=700x187
2026-12-01 17:47:14 UTC  CROP  P10 P10_c02.jpg scan_box=829,928,1078,1024 size=700x270
2026-12-01 17:47:14 UTC  CROP  P17 P17_c01.jpg scan_box=1457,1245,1652,1353 size=700x388
2026-12-01 17:47:15 UTC  CROP  P18 P18_c01.jpg scan_box=556,1371,675,1468 size=700x571
2026-12-01 17:47:15 UTC  CROP  P20 P20_c01.jpg scan_box=1157,1360,1328,1441 size=700x332
2026-12-01 17:47:16 UTC  CROP  P21 P21_c01.jpg scan_box=555,1466,660,1556 size=700x600
2026-12-01 17:47:16 UTC  CROP  P29 P29_c01.jpg scan_box=452,1737,600,1817 size=700x378
2026-12-01 17:47:16 UTC  CROP  P29 P29_c02.jpg scan_box=626,1730,951,1820 size=700x194
2026-12-01 17:47:17 UTC  CROP  P31 P31_c01.jpg scan_box=1302,1800,1454,1881 size=700x373
2026-12-01 17:47:17 UTC  CROP  P31 P31_c02.jpg scan_box=1472,1815,1585,1890 size=700x465
2026-12-01 17:48:16 UTC  READINGS  places=13 letters=25 seen_sha256=0b32d248b7c046685e7fb2b1d8d04e4cbbaf852f316e696571bdb0d6c4021fc3
2026-12-01 17:49:00 UTC  CROP  P29 P29_c03.jpg scan_box=468,1750,532,1812 size=700x678
2026-12-01 17:49:53 UTC  APPLY  places=13 changed=8 page_sha256=67f5aff236ae08856648aed3ab6b5e6218853da27d682c978fe1620ff3ba2f3d answers_sha256=f83098d5bb55635fd42c3a535ae1db0eff0b6d3d59113ca72503cb7bdf2447e6 unknown_commands=0
2026-12-01 17:49:53 UTC  DONE  all conditions hold
2026-12-01 18:25:49 UTC  DONE  all conditions hold
```
