# How the run worked: Q157x5a_14_157-5_599

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_14_157-5_599

Page: cote 157-5, scan 599. Written by tools/done.py from out/progress.log, 2026-12-03 20:22:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 5 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:20:14 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=19
2026-12-03 20:20:24 UTC  CROP  P01 P01_c01.jpg scan_box=580,159,1124,287 size=700x165
2026-12-03 20:20:24 UTC  CROP  P01 P01_c02.jpg scan_box=649,263,1076,421 size=700x259
2026-12-03 20:20:24 UTC  CROP  P02 P02_c01.jpg scan_box=1544,407,1665,491 size=700x486
2026-12-03 20:20:24 UTC  CROP  P03 P03_c01.jpg scan_box=1092,482,1292,598 size=700x406
2026-12-03 20:20:24 UTC  CROP  P05 P05_c01.jpg scan_box=953,586,1572,704 size=700x133
2026-12-03 20:20:24 UTC  CROP  P06 P06_c01.jpg scan_box=284,748,592,910 size=700x368
2026-12-03 20:20:24 UTC  CROP  P07 P07_c01.jpg scan_box=598,794,673,885 size=577x700
2026-12-03 20:20:24 UTC  CROP  P08 P08_c01.jpg scan_box=682,760,813,865 size=700x561
2026-12-03 20:20:25 UTC  CROP  P12 P12_c01.jpg scan_box=811,964,1661,1189 size=700x185
2026-12-03 20:20:35 UTC  CROP  P12 P12_c02.jpg scan_box=269,1188,804,1394 size=700x270
2026-12-03 20:20:35 UTC  CROP  P13 P13_c01.jpg scan_box=587,1229,741,1365 size=700x618
2026-12-03 20:20:35 UTC  CROP  P14 P14_c01.jpg scan_box=724,1175,997,1283 size=700x277
2026-12-03 20:20:35 UTC  CROP  P17 P17_c01.jpg scan_box=1081,1201,1646,1365 size=700x203
2026-12-03 20:20:35 UTC  CROP  P18 P18_c01.jpg scan_box=276,1344,1646,1614 size=700x138
2026-12-03 20:20:35 UTC  CROP  P19 P19_c01.jpg scan_box=252,1545,1317,1888 size=700x225
2026-12-03 20:20:36 UTC  CROP  P19 P19_c02.jpg scan_box=804,1649,1576,2103 size=700x412
2026-12-03 20:20:36 UTC  CROP  P20 P20_c01.jpg scan_box=15,1712,339,2040 size=691x700 on=page.jpg
2026-12-03 20:20:57 UTC  READINGS  places=14 letters=14 seen_sha256=b5b859e8a640c534df4d7c87288bedd47badb65240dbc13917d0b26767ea0ea9
2026-12-03 20:22:01 UTC  APPLY-STOPPED  rows P19 and P20 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:22:09 UTC  APPLY-STOPPED  rows P19 and P20 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:22:21 UTC  APPLY  places=14 changed=9 page_sha256=d6767e07d34adfb7c1ec68f4e90d418609bd4a094ea54c61cc09b74f2a2ba736 answers_sha256=4fbf127825498226347cf5b00b8df0b349d349a91bdd7e6b572ea6223099a75a unknown_commands=0
2026-12-03 20:22:21 UTC  DONE  all conditions hold
2026-12-03 20:22:32 UTC  DONE  all conditions hold
```
