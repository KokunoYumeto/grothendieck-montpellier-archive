# How the run worked: Q84_14_84_152

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_14_84_152

Page: cote 84, scan 152. Written by tools/done.py from out/progress.log, 2026-12-02 12:23:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:00:33 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=12
2026-12-02 12:02:05 UTC  CROP  P01 P01_c01.jpg scan_box=114,26,562,226 size=700x312
2026-12-02 12:02:05 UTC  CROP  P01 P01_c02.jpg scan_box=750,18,1345,134 size=700x136
2026-12-02 12:02:05 UTC  CROP  P03 P03_c01.jpg scan_box=114,369,556,531 size=700x257
2026-12-02 12:02:05 UTC  CROP  P03 P03_c02.jpg scan_box=1400,329,2080,480 size=700x155
2026-12-02 12:02:06 UTC  CROP  P04 P04_c01.jpg scan_box=519,480,805,673 size=700x472
2026-12-02 12:02:06 UTC  CROP  P05 P05_c01.jpg scan_box=1578,645,2011,757 size=700x181
2026-12-02 12:02:06 UTC  CROP  P05 P05_c02.jpg scan_box=1644,485,2092,629 size=700x225
2026-12-02 12:02:06 UTC  CROP  P05 P05_c03.jpg scan_box=1321,486,1558,618 size=700x390
2026-12-02 12:02:06 UTC  CROP  P06 P06_c01.jpg scan_box=1680,866,2142,1112 size=700x373
2026-12-02 12:02:07 UTC  CROP  P07 P07_c01.jpg scan_box=1640,1136,1827,1250 size=700x427
2026-12-02 12:02:07 UTC  CROP  P08 P08_c01.jpg scan_box=1019,1263,1505,1379 size=700x167
2026-12-02 12:02:07 UTC  CROP  P08 P08_c02.jpg scan_box=1565,1224,2061,1353 size=700x182
2026-12-02 12:02:07 UTC  CROP  P09 P09_c01.jpg scan_box=1747,1342,2340,1491 size=700x176
2026-12-02 12:02:07 UTC  CROP  P10 P10_c01.jpg scan_box=111,1467,441,1554 size=700x185 on=G03
2026-12-02 12:02:08 UTC  CROP  P11 P11_c01.jpg scan_box=323,1546,659,1631 size=700x177
2026-12-02 12:02:08 UTC  CROP  P12 P12_c01.jpg scan_box=1143,1489,1842,1639 size=700x150
2026-12-02 12:03:00 UTC  CROP  P08 P08_c03.jpg scan_box=1596,1231,1724,1322 size=700x498
2026-12-02 12:03:36 UTC  READINGS  places=11 letters=20 seen_sha256=8f079469197dec93822193eebcff2d548d9c771f68718222a0c005ca180f99ce
2026-12-02 12:06:47 UTC  APPLY  places=11 changed=7 page_sha256=6171884439bf88d357c7fe65c10fd41e4c3629dda6cbe47f497941784b22d943 answers_sha256=daf7a15379b94f0ae751ad68dad81367c3ba7b535c9d7964fd7ef52770954ba2 unknown_commands=0
2026-12-02 12:06:47 UTC  DONE  all conditions hold
2026-12-02 12:22:35 UTC  APPLY  places=11 changed=7 page_sha256=6171884439bf88d357c7fe65c10fd41e4c3629dda6cbe47f497941784b22d943 answers_sha256=c061ea53197fda5c6d4b859f8a66e4f87d99810975dee35c1015b1dfd288828e unknown_commands=0
2026-12-02 12:22:35 UTC  DONE  all conditions hold
2026-12-02 12:23:31 UTC  DONE  all conditions hold
```
