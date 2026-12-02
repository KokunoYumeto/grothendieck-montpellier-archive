# How the run worked: Q142s_11_142_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_11_142_078

Page: cote 142, scan 78. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:37 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=27
2026-12-02 15:45:10 UTC  CROP  P01 P01_c01.jpg scan_box=1169,79,1496,188 size=700x233
2026-12-02 15:45:10 UTC  CROP  P02 P02_c01.jpg scan_box=1413,262,1680,416 size=700x404
2026-12-02 15:45:10 UTC  CROP  P06 P06_c01.jpg scan_box=314,618,687,701 size=700x156
2026-12-02 15:45:11 UTC  CROP  P07 P07_c01.jpg scan_box=1255,598,1340,664 size=700x544
2026-12-02 15:45:11 UTC  CROP  P09 P09_c01.jpg scan_box=608,909,784,1013 size=700x414
2026-12-02 15:45:11 UTC  CROP  P11 P11_c01.jpg scan_box=564,1311,696,1423 size=700x594
2026-12-02 15:45:11 UTC  CROP  P12 P12_c01.jpg scan_box=775,1307,874,1415 size=642x700
2026-12-02 15:45:11 UTC  CROP  P13 P13_c01.jpg scan_box=1144,1299,1359,1408 size=700x355
2026-12-02 15:45:11 UTC  CROP  P14 P14_c01.jpg scan_box=786,1389,952,1522 size=700x561
2026-12-02 15:45:11 UTC  CROP  P15 P15_c01.jpg scan_box=1186,1398,1378,1476 size=700x284
2026-12-02 15:45:12 UTC  CROP  P16 P16_c01.jpg scan_box=1477,1374,1659,1489 size=700x442
2026-12-02 15:45:12 UTC  CROP  P17 P17_c01.jpg scan_box=193,1469,1026,1605 size=700x114
2026-12-02 15:45:12 UTC  CROP  P18 P18_c01.jpg scan_box=1002,1567,1157,1662 size=700x429
2026-12-02 15:45:12 UTC  CROP  P19 P19_c01.jpg scan_box=317,1727,546,1816 size=700x272
2026-12-02 15:45:12 UTC  CROP  P23 P23_c01.jpg scan_box=622,2013,1074,2126 size=700x175
2026-12-02 15:45:12 UTC  CROP  P26 P26_c01.jpg scan_box=366,2284,608,2343 size=700x171
2026-12-02 15:45:12 UTC  CROP  P27 P27_c01.jpg scan_box=1513,2264,1680,2343 size=700x331
2026-12-02 15:45:13 UTC  CROP  P28 P28_c01.jpg scan_box=0,1223,363,1722 size=509x700
2026-12-02 15:45:13 UTC  CROP  P29 P29_c01.jpg scan_box=0,1530,271,2181 size=291x700 on=page.jpg
2026-12-02 15:46:35 UTC  CROP  X01 X01_c01.jpg scan_box=312,1140,628,1248 size=700x239 on=G04
2026-12-02 15:46:35 UTC  CROP  X02 X02_c01.jpg scan_box=268,1952,643,2063 size=700x207 on=G05
2026-12-02 15:46:35 UTC  CROP  P28 P28_c02.jpg scan_box=0,1203,407,2240 size=275x700
2026-12-02 15:48:43 UTC  READINGS  places=19 letters=27 seen_sha256=c60c25fd5d7eb489ac945158deb674eb5e706f166961ec7677b45047001322d1
2026-12-02 15:49:19 UTC  CROP  P29 P29_c02.jpg scan_box=0,1235,367,1894 size=390x700 on=page.jpg
2026-12-02 15:53:03 UTC  APPLY  places=19 changed=12 page_sha256=30580fbce3ea8c9fd85ffe60e986e0b693e1ae6bc5e8bf75a18a9fd85f8d1a9a answers_sha256=d25b369fdcb080ad7e0f9ca59a48b6ca9296a1bc782ad33c2f65417f6b03f126 unknown_commands=0
2026-12-02 15:53:03 UTC  DONE  all conditions hold
```
