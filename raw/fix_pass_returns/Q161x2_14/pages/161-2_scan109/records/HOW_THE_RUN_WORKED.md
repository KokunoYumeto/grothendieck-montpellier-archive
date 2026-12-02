# How the run worked: Q161x2_14_161-2_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_14_161-2_109

Page: cote 161-2, scan 109. Written by tools/done.py from out/progress.log, 2026-12-02 08:48:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:21:19 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=21
2026-12-02 08:22:28 UTC  CROP  P01 P01_c01.jpg scan_box=575,164,807,245 size=700x244
2026-12-02 08:22:28 UTC  CROP  P02 P02_c01.jpg scan_box=190,259,435,382 size=700x351
2026-12-02 08:22:28 UTC  CROP  P05 P05_c01.jpg scan_box=601,511,992,621 size=700x197
2026-12-02 08:22:28 UTC  CROP  P05 P05_c02.jpg scan_box=208,698,333,854 size=561x700
2026-12-02 08:22:28 UTC  CROP  P06 P06_c01.jpg scan_box=225,876,643,996 size=700x201
2026-12-02 08:22:28 UTC  CROP  P08 P08_c01.jpg scan_box=787,1042,1189,1200 size=700x275
2026-12-02 08:22:28 UTC  CROP  P11 P11_c01.jpg scan_box=804,1239,921,1320 size=700x485
2026-12-02 08:22:29 UTC  CROP  P11 P11_c02.jpg scan_box=1038,1304,1324,1380 size=700x186
2026-12-02 08:22:29 UTC  CROP  P13 P13_c01.jpg scan_box=1269,1394,1366,1486 size=700x664
2026-12-02 08:22:29 UTC  CROP  P14 P14_c01.jpg scan_box=1336,1364,1564,1479 size=700x353
2026-12-02 08:22:29 UTC  CROP  P18 P18_c01.jpg scan_box=1228,1789,1388,1883 size=700x411
2026-12-02 08:22:29 UTC  CROP  P18 P18_c02.jpg scan_box=1442,1790,1566,1870 size=700x452
2026-12-02 08:22:29 UTC  CROP  P20 P20_c01.jpg scan_box=70,2034,647,2223 size=700x229 on=page.jpg
2026-12-02 08:22:29 UTC  CROP  P20 P20_c02.jpg scan_box=305,2124,592,2223 size=700x241 on=page.jpg
2026-12-02 08:22:30 UTC  CROP  P21 P21_c01.jpg scan_box=913,2105,1514,2219 size=700x133 on=page.jpg
2026-12-02 08:22:30 UTC  CROP  P21 P21_c02.jpg scan_box=1219,2152,1491,2219 size=700x172 on=page.jpg
2026-12-02 08:23:36 UTC  READINGS  places=12 letters=23 seen_sha256=4a973bd022583c84e671cc1074a69f64ef92149118ef42eba12bdf0007016c9a
2026-12-02 08:24:44 UTC  CROP  P05 P05_c03.jpg scan_box=446,705,544,798 size=700x664 on=G01
2026-12-02 08:24:44 UTC  CROP  X01 X01_c01.jpg scan_box=1504,1594,1602,1663 size=700x493 on=G03
2026-12-02 08:26:05 UTC  APPLY  places=12 changed=5 page_sha256=53c0fddc487bd5d4a5fea705ce5554956e1a2980b7052ed1da64bf0736541f55 answers_sha256=edef9db34e181aba841ca0f94484b39596332ece308dc91216604b4523677f3d unknown_commands=0
2026-12-02 08:26:05 UTC  DONE  all conditions hold
2026-12-02 08:48:36 UTC  DONE  all conditions hold
```
