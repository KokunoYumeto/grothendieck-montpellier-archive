# How the run worked: Q157x5_96_157-5_513

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_96_157-5_513

Page: cote 157-5, scan 513. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:11:47 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=25
2026-12-03 17:13:46 UTC  CROP  P01 P01_c01.jpg scan_box=980,245,1210,329 size=700x256
2026-12-03 17:13:47 UTC  CROP  P02 P02_c01.jpg scan_box=495,377,889,468 size=700x162
2026-12-03 17:13:47 UTC  CROP  P03 P03_c01.jpg scan_box=228,471,1024,577 size=700x93
2026-12-03 17:13:48 UTC  CROP  P04 P04_c01.jpg scan_box=442,660,623,744 size=700x325
2026-12-03 17:13:48 UTC  CROP  P06 P06_c01.jpg scan_box=342,753,488,858 size=700x503
2026-12-03 17:13:49 UTC  CROP  P08 P08_c01.jpg scan_box=343,855,484,951 size=700x477
2026-12-03 17:13:49 UTC  CROP  P09 P09_c01.jpg scan_box=858,834,1007,936 size=700x479
2026-12-03 17:13:50 UTC  CROP  P11 P11_c01.jpg scan_box=599,1036,1029,1142 size=700x173
2026-12-03 17:13:50 UTC  CROP  P11 P11_c02.jpg scan_box=1120,968,1438,1071 size=700x227
2026-12-03 17:13:51 UTC  CROP  P12 P12_c01.jpg scan_box=348,1225,497,1332 size=700x503
2026-12-03 17:13:51 UTC  CROP  P17 P17_c01.jpg scan_box=1329,1517,1671,1638 size=700x248 on=G03
2026-12-03 17:13:51 UTC  CROP  P19 P19_c01.jpg scan_box=523,1608,874,1720 size=700x223
2026-12-03 17:13:52 UTC  CROP  P21 P21_c01.jpg scan_box=240,1692,964,1897 size=700x198
2026-12-03 17:13:52 UTC  CROP  P23 P23_c01.jpg scan_box=1179,1871,1612,1958 size=700x141
2026-12-03 17:13:53 UTC  CROP  P25 P25_c01.jpg scan_box=659,2052,1097,2235 size=700x292
2026-12-03 17:13:53 UTC  CROP  P25 P25_c02.jpg scan_box=1010,2201,1671,2341 size=700x148
2026-12-03 17:13:54 UTC  CROP  P26 P26_c01.jpg scan_box=159,1008,263,1116 size=674x700 on=page.jpg
2026-12-03 17:15:54 UTC  CROP  P11 P11_c03.jpg scan_box=1121,998,1219,1091 size=700x664
2026-12-03 17:16:17 UTC  READINGS  places=15 letters=15 seen_sha256=87209b40290c8d6c32c1f1ca63e07ba373f0368afb30b12e27ef9f7978a2056e
2026-12-03 17:19:52 UTC  APPLY  places=15 changed=12 page_sha256=cd0313c17bf00013c8564cd1321fe577667747640b2840583165489299192b8b answers_sha256=96e8de146152423c37829df49c44df6f09c2c9e76a52e642278dbf4122d8d95e unknown_commands=0
2026-12-03 17:19:52 UTC  DONE  all conditions hold
```
