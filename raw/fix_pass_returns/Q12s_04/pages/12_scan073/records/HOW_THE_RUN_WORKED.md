# How the run worked: Q12s_04_12_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_04_12_073

Page: cote 12, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 16:30:02 UTC.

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
| a letter | 1 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:00:01 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=15
2026-12-02 16:02:19 UTC  CROP  P02 P02_c01.jpg scan_box=390,49,597,185 size=700x460
2026-12-02 16:02:19 UTC  CROP  P04 P04_c01.jpg scan_box=286,302,561,441 size=700x354
2026-12-02 16:02:20 UTC  CROP  P05 P05_c01.jpg scan_box=80,487,446,640 size=700x293 on=page.jpg
2026-12-02 16:02:21 UTC  CROP  P05 P05_c02.jpg scan_box=850,476,1285,632 size=700x251 on=page.jpg
2026-12-02 16:02:21 UTC  CROP  P07 P07_c01.jpg scan_box=879,876,1136,956 size=700x218
2026-12-02 16:02:21 UTC  CROP  P08 P08_c01.jpg scan_box=1288,851,1562,956 size=700x268
2026-12-02 16:02:22 UTC  CROP  P09 P09_c01.jpg scan_box=246,1176,347,1273 size=700x672 on=G03
2026-12-02 16:02:22 UTC  CROP  P10 P10_c01.jpg scan_box=299,1167,636,1252 size=700x177 on=G03
2026-12-02 16:02:23 UTC  CROP  P11 P11_c01.jpg scan_box=765,1149,962,1230 size=700x288 on=G03
2026-12-02 16:02:23 UTC  CROP  P12 P12_c01.jpg scan_box=1106,1283,1401,1441 size=700x375
2026-12-02 16:02:24 UTC  CROP  P13 P13_c01.jpg scan_box=916,1428,1332,1501 size=700x123 on=G03
2026-12-02 16:02:24 UTC  CROP  P14 P14_c01.jpg scan_box=743,1508,903,1634 size=700x551 on=page.jpg
2026-12-02 16:02:24 UTC  CROP  P15 P15_c01.jpg scan_box=66,1607,329,1689 size=700x218
2026-12-02 16:02:25 UTC  CROP  P17 P17_c01.jpg scan_box=83,323,309,594 size=584x700
2026-12-02 16:04:24 UTC  CROP  P12 P12_c02.jpg scan_box=654,1292,1006,1467 size=700x348 on=G03
2026-12-02 16:24:57 UTC  READINGS  places=13 letters=14 seen_sha256=743b10f303871d5fe04f3f9fcad533014f050d3cbfa6212bd94e3bf65b3b56de
2026-12-02 16:25:05 UTC  CROP  P05 P05_c03.jpg scan_box=391,723,727,823 size=700x208
2026-12-02 16:26:15 UTC  APPLY  places=13 changed=6 page_sha256=4294d1eeeb41de0926b32692a1231b2b95998c1039c3933688a15ce8d2d2a8fe answers_sha256=7474fe6db12f0c336375fe987d311d4660140632708df6bc0f2686fd6a3eb55c unknown_commands=0
2026-12-02 16:26:16 UTC  DONE  all conditions hold
2026-12-02 16:30:02 UTC  DONE  all conditions hold
```
