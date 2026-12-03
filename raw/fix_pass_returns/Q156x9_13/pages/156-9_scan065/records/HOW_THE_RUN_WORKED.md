# How the run worked: Q156x9_13_156-9_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_13_156-9_065

Page: cote 156-9, scan 65. Written by tools/done.py from out/progress.log, 2026-12-03 15:09:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 10 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 4 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:52:26 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=32
2026-12-03 14:53:54 UTC  CROP  P01 P01_c01.jpg scan_box=640,125,847,232 size=700x362
2026-12-03 14:53:54 UTC  CROP  P02 P02_c01.jpg scan_box=1014,217,1577,335 size=700x147
2026-12-03 14:53:54 UTC  CROP  P04 P04_c01.jpg scan_box=729,431,955,520 size=700x276
2026-12-03 14:53:55 UTC  CROP  P04 P04_c02.jpg scan_box=1136,431,1367,527 size=700x291
2026-12-03 14:53:55 UTC  CROP  P07 P07_c01.jpg scan_box=366,719,803,796 size=700x123
2026-12-03 14:53:55 UTC  CROP  P13 P13_c01.jpg scan_box=1081,1311,1231,1395 size=700x392
2026-12-03 14:53:55 UTC  CROP  P14 P14_c01.jpg scan_box=584,1370,819,1453 size=700x247
2026-12-03 14:53:55 UTC  CROP  P17 P17_c01.jpg scan_box=1406,1393,1547,1460 size=700x333
2026-12-03 14:53:56 UTC  CROP  P18 P18_c01.jpg scan_box=254,1681,529,1757 size=700x193
2026-12-03 14:53:56 UTC  CROP  P22 P22_c01.jpg scan_box=260,1973,560,2065 size=700x215
2026-12-03 14:53:56 UTC  CROP  P25 P25_c01.jpg scan_box=851,2054,1243,2135 size=700x145
2026-12-03 14:53:56 UTC  CROP  P26 P26_c01.jpg scan_box=235,2183,297,2234 size=700x576 on=G05
2026-12-03 14:53:57 UTC  CROP  P27 P27_c01.jpg scan_box=357,2178,462,2234 size=700x373 on=G05
2026-12-03 14:53:57 UTC  CROP  P28 P28_c01.jpg scan_box=711,2127,1390,2222 size=700x98
2026-12-03 14:53:57 UTC  CROP  P31 P31_c01.jpg scan_box=950,2255,1426,2326 size=700x104
2026-12-03 14:53:57 UTC  CROP  P32 P32_c01.jpg scan_box=1435,2249,1552,2323 size=700x443 on=G05
2026-12-03 14:53:57 UTC  CROP  P33 P33_c01.jpg scan_box=19,1282,244,1554 size=579x700 on=page.jpg
2026-12-03 14:53:58 UTC  CROP  X01 X01_c01.jpg scan_box=969,615,1251,687 size=700x179 on=G02
2026-12-03 14:53:58 UTC  CROP  X02 X02_c01.jpg scan_box=375,802,676,886 size=700x195 on=G02
2026-12-03 14:53:58 UTC  CROP  X03 X03_c01.jpg scan_box=994,802,1179,878 size=700x288 on=G02
2026-12-03 14:53:58 UTC  CROP  X04 X04_c01.jpg scan_box=697,999,948,1090 size=700x254 on=G02
2026-12-03 14:54:58 UTC  READINGS  places=20 letters=38 seen_sha256=9504edb4f4bbf46bbb88c70815e15ef6111aa39adb6b27147e40c24a59021299
2026-12-03 14:56:09 UTC  CROP  X04 X04_c02.jpg scan_box=1012,1003,1292,1091 size=700x220 on=G02
2026-12-03 14:56:09 UTC  CROP  X04 X04_c03.jpg scan_box=1428,1011,1627,1113 size=700x359 on=G02
2026-12-03 14:56:09 UTC  CROP  X05 X05_c01.jpg scan_box=715,1884,882,1956 size=700x302 on=G04
2026-12-03 14:56:09 UTC  CROP  P31 P31_c02.jpg scan_box=1298,2262,1539,2329 size=700x195 on=G05
2026-12-03 14:56:31 UTC  CROP  P31 P31_c03.jpg scan_box=691,1512,738,1567 size=598x700 on=G03
2026-12-03 14:57:51 UTC  APPLY  places=20 changed=17 page_sha256=c3a451be8915955e2686206b8bfadbba00b422576b29825c962299ad0c8f4e8b answers_sha256=d32239f25f8d73cdb5552b7565836dca43f08480b96647be76e93aed4b0d854a unknown_commands=0
2026-12-03 14:57:51 UTC  DONE  all conditions hold
2026-12-03 15:09:17 UTC  DONE  all conditions hold
```
