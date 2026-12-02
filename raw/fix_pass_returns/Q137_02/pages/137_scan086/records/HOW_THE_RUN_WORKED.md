# How the run worked: Q137_02_137_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_02_137_086

Page: cote 137, scan 86. Written by tools/done.py from out/progress.log, 2026-12-02 12:50:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:32:03 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=14
2026-12-02 12:34:57 UTC  CROP  P01 P01_c01.jpg scan_box=310,49,494,134 size=700x323
2026-12-02 12:34:57 UTC  CROP  P03 P03_c01.jpg scan_box=293,200,635,263 size=700x129
2026-12-02 12:34:57 UTC  CROP  P04 P04_c01.jpg scan_box=1183,193,1467,260 size=700x165
2026-12-02 12:34:58 UTC  CROP  P05 P05_c01.jpg scan_box=448,353,650,446 size=700x322
2026-12-02 12:34:58 UTC  CROP  P05 P05_c02.jpg scan_box=1004,359,1186,416 size=700x219
2026-12-02 12:34:58 UTC  CROP  P07 P07_c01.jpg scan_box=1082,448,1307,535 size=700x271
2026-12-02 12:34:58 UTC  CROP  P08 P08_c01.jpg scan_box=784,600,1254,706 size=700x158
2026-12-02 12:34:58 UTC  CROP  P08 P08_c02.jpg scan_box=1247,603,1514,708 size=700x275
2026-12-02 12:34:59 UTC  CROP  P09 P09_c01.jpg scan_box=614,797,964,877 size=700x160
2026-12-02 12:34:59 UTC  CROP  P10 P10_c01.jpg scan_box=672,883,809,953 size=700x358
2026-12-02 12:34:59 UTC  CROP  P11 P11_c01.jpg scan_box=1375,1029,1501,1140 size=700x617 on=page.jpg
2026-12-02 12:34:59 UTC  CROP  P12 P12_c01.jpg scan_box=462,1194,722,1287 size=700x250
2026-12-02 12:34:59 UTC  CROP  P12 P12_c02.jpg scan_box=963,1193,1139,1260 size=700x266
2026-12-02 12:34:59 UTC  CROP  P12 P12_c03.jpg scan_box=1177,1188,1455,1268 size=700x201
2026-12-02 12:35:00 UTC  CROP  P14 P14_c01.jpg scan_box=849,1443,1175,1516 size=700x157
2026-12-02 12:38:48 UTC  READINGS  places=12 letters=22 seen_sha256=479708b31b1b591ea32375f90842a42ee0c13a8f631336649749320cc69bd8b4
2026-12-02 12:41:05 UTC  CROP  P05 P05_c03.jpg scan_box=1308,272,1456,346 size=700x350
2026-12-02 12:41:05 UTC  CROP  P08 P08_c03.jpg scan_box=912,606,1036,682 size=700x429
2026-12-02 12:49:49 UTC  APPLY  places=12 changed=5 page_sha256=2737228567c5ba2b44b5d113ffde323d2d02487cbabaffa1bc0352445b6d45ec answers_sha256=b7d2f2aeefef25abf29c09fb30d1d1b11be5065d509456c17f45f23d98e49f01 unknown_commands=0
2026-12-02 12:49:49 UTC  DONE  all conditions hold
2026-12-02 12:50:35 UTC  DONE  all conditions hold
```
