# How the run worked: Q33_05_33_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_05_33_074

Page: cote 33, scan 74. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:33:05 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=15
2026-12-02 12:34:28 UTC  CROP  P01 P01_c01.jpg scan_box=519,128,698,218 size=700x352
2026-12-02 12:34:28 UTC  CROP  P02 P02_c01.jpg scan_box=947,221,1060,283 size=700x384
2026-12-02 12:34:28 UTC  CROP  P02 P02_c02.jpg scan_box=1543,215,1655,290 size=700x469
2026-12-02 12:34:28 UTC  CROP  P03 P03_c01.jpg scan_box=907,272,1205,338 size=700x155
2026-12-02 12:34:29 UTC  CROP  P04 P04_c01.jpg scan_box=140,322,584,671 size=700x550 on=page.jpg
2026-12-02 12:34:29 UTC  CROP  P05 P05_c01.jpg scan_box=944,341,1266,507 size=700x361
2026-12-02 12:34:29 UTC  CROP  P05 P05_c02.jpg scan_box=1390,388,1514,513 size=694x700
2026-12-02 12:34:29 UTC  CROP  P06 P06_c01.jpg scan_box=296,737,561,879 size=700x375
2026-12-02 12:34:29 UTC  CROP  P08 P08_c01.jpg scan_box=280,1085,488,1256 size=700x575
2026-12-02 12:34:29 UTC  CROP  P08 P08_c02.jpg scan_box=935,1120,1242,1254 size=700x306
2026-12-02 12:34:29 UTC  CROP  P09 P09_c01.jpg scan_box=588,1297,735,1364 size=700x319
2026-12-02 12:34:30 UTC  CROP  P10 P10_c01.jpg scan_box=1564,1227,1644,1334 size=523x700 on=page.jpg
2026-12-02 12:34:30 UTC  CROP  P11 P11_c01.jpg scan_box=404,1415,582,1544 size=700x507
2026-12-02 12:34:30 UTC  CROP  P12 P12_c01.jpg scan_box=435,1584,725,1671 size=700x210
2026-12-02 12:34:30 UTC  CROP  P13 P13_c01.jpg scan_box=1200,1767,1421,1835 size=700x215
2026-12-02 12:34:30 UTC  CROP  P14 P14_c01.jpg scan_box=478,1927,625,2033 size=700x505
2026-12-02 12:35:54 UTC  READINGS  places=13 letters=24 seen_sha256=62ed1f7a316a3999559f9425843c123dd149376687e5139c70ed8c89ee0f1607
2026-12-02 12:37:32 UTC  CROP  P05 P05_c03.jpg scan_box=685,572,872,648 size=700x284
2026-12-02 12:37:32 UTC  CROP  P11 P11_c02.jpg scan_box=968,1410,1142,1518 size=700x434
2026-12-02 12:40:14 UTC  APPLY  places=13 changed=8 page_sha256=78fd0b616f7bbb0a7d3edfac4439d1144b4a34491a9def772d05ec892806aefc answers_sha256=6c87ee2d9cb1cbac78cf79e05c5e0a0e5a4d4c1d16ed5a45a8c91095a03d20d8 unknown_commands=0
2026-12-02 12:40:14 UTC  DONE  all conditions hold
2026-12-02 13:05:28 UTC  DONE  all conditions hold
```
