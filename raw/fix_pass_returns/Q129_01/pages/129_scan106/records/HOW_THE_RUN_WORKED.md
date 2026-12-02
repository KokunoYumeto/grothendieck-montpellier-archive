# How the run worked: Q129_01_129_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q129_01_129_106

Page: cote 129, scan 106. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 9 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:46 UTC  PLACES  places=15 pictures=4 his=9 placed_by_map=22
2026-12-02 08:24:03 UTC  CROP  P02 P02_c01.jpg scan_box=117,217,421,296 size=700x182
2026-12-02 08:24:03 UTC  CROP  P02 P02_c02.jpg scan_box=510,218,700,290 size=700x265
2026-12-02 08:24:03 UTC  CROP  P03 P03_c01.jpg scan_box=362,525,609,602 size=700x218
2026-12-02 08:24:03 UTC  CROP  P07 P07_c01.jpg scan_box=371,776,606,856 size=700x238
2026-12-02 08:24:03 UTC  CROP  P08 P08_c01.jpg scan_box=976,787,1212,851 size=700x190
2026-12-02 08:24:04 UTC  CROP  P10 P10_c01.jpg scan_box=1370,775,1660,852 size=700x186
2026-12-02 08:24:04 UTC  CROP  P11 P11_c01.jpg scan_box=871,866,976,933 size=700x447
2026-12-02 08:24:04 UTC  CROP  P13 P13_c01.jpg scan_box=614,953,713,1013 size=700x424
2026-12-02 08:24:04 UTC  CROP  P15 P15_c01.jpg scan_box=807,1038,962,1114 size=700x343
2026-12-02 08:24:04 UTC  CROP  P16 P16_c01.jpg scan_box=181,1086,391,1314 size=645x700
2026-12-02 08:24:04 UTC  CROP  P17 P17_c01.jpg scan_box=776,1154,1154,1326 size=700x319
2026-12-02 08:24:04 UTC  CROP  P17 P17_c02.jpg scan_box=1267,1138,1592,1228 size=700x194
2026-12-02 08:24:05 UTC  CROP  P19 P19_c01.jpg scan_box=743,1457,1053,1567 size=700x248
2026-12-02 08:24:05 UTC  CROP  P19 P19_c02.jpg scan_box=1135,1437,1297,1568 size=700x566
2026-12-02 08:24:05 UTC  CROP  P20 P20_c01.jpg scan_box=609,1747,1106,1832 size=700x120
2026-12-02 08:24:05 UTC  CROP  P22 P22_c01.jpg scan_box=1357,1725,1655,1825 size=700x235
2026-12-02 08:24:05 UTC  CROP  P23 P23_c01.jpg scan_box=254,1849,581,1920 size=700x152
2026-12-02 08:24:05 UTC  CROP  P23 P23_c02.jpg scan_box=547,1844,863,2089 size=700x543
2026-12-02 08:24:05 UTC  CROP  P24 P24_c01.jpg scan_box=19,2070,149,2135 size=700x350 on=page.jpg
2026-12-02 08:25:07 UTC  CROP  P24 P24_c02.jpg scan_box=822,327,1053,410 size=700x252 on=G01
2026-12-02 08:26:22 UTC  READINGS  places=15 letters=29 seen_sha256=6a83ccde189c70a18af275c63afebc36bacbe37a643fbfe83cda46af2c386cf3
2026-12-02 08:26:38 UTC  CROP  P20 P20_c02.jpg scan_box=468,1744,1285,1837 size=700x80
2026-12-02 08:31:17 UTC  APPLY  places=15 changed=12 page_sha256=6ab998f3ec8a9860e929775638a4a008f34f106c7a385018387fe1af79e85a68 answers_sha256=697f1cfe299be3f1e1036f8df5140deab8c2e56583e1c560c4cf8339dfeb886f unknown_commands=0
2026-12-02 08:31:17 UTC  DONE  all conditions hold
2026-12-02 09:12:01 UTC  DONE  all conditions hold
```
