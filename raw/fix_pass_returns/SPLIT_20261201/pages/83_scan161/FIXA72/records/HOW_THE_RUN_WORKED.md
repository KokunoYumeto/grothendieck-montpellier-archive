# How the run worked: FIXA72_83_161

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA72_83_161

Page: cote 83, scan 161. Written by tools/done.py from out/progress.log, 2026-12-01 15:30:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:27:02 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=10
2026-12-01 15:27:31 UTC  CROP  P03 P03_c01.jpg scan_box=237,367,519,497 size=700x323
2026-12-01 15:27:31 UTC  CROP  P05 P05_c01.jpg scan_box=857,982,1013,1036 size=700x242
2026-12-01 15:27:31 UTC  CROP  P06 P06_c01.jpg scan_box=558,1371,743,1507 size=700x515
2026-12-01 15:27:31 UTC  CROP  P07 P07_c01.jpg scan_box=1213,1452,1424,1562 size=700x365
2026-12-01 15:27:31 UTC  CROP  P08 P08_c01.jpg scan_box=624,1555,1157,1666 size=700x146
2026-12-01 15:27:31 UTC  CROP  P08 P08_c02.jpg scan_box=934,1552,1136,1629 size=700x267
2026-12-01 15:27:31 UTC  CROP  P10 P10_c01.jpg scan_box=912,1882,1089,1972 size=700x356
2026-12-01 15:27:31 UTC  CROP  P11 P11_c01.jpg scan_box=666,1977,1137,2122 size=700x215
2026-12-01 15:27:31 UTC  CROP  P12 P12_c01.jpg scan_box=1003,2071,1232,2174 size=700x315
2026-12-01 15:27:31 UTC  CROP  P13 P13_c01.jpg scan_box=1007,2166,1228,2265 size=700x314
2026-12-01 15:27:31 UTC  CROP  P15 P15_c01.jpg scan_box=711,2246,1067,2355 size=700x214
2026-12-01 15:27:31 UTC  CROP  P15 P15_c02.jpg scan_box=1177,2228,1638,2340 size=700x170
2026-12-01 15:27:46 UTC  CROP  P08 P08_c03.jpg scan_box=679,1621,863,1727 size=700x403
2026-12-01 15:27:47 UTC  CROP  P08 P08_c04.jpg scan_box=595,1576,856,1683 size=700x287
2026-12-01 15:27:47 UTC  CROP  P08 P08_c05.jpg scan_box=578,1543,1153,1714 size=700x208
2026-12-01 15:27:47 UTC  CROP  P12 P12_c02.jpg scan_box=663,2045,1234,2173 size=700x157
2026-12-01 15:27:47 UTC  CROP  P12 P12_c03.jpg scan_box=1132,2040,1224,2146 size=608x700
2026-12-01 15:27:47 UTC  CROP  P12 P12_c04.jpg scan_box=1012,2074,1146,2159 size=700x444
2026-12-01 15:27:47 UTC  CROP  P15 P15_c03.jpg scan_box=849,2206,1338,2347 size=700x202
2026-12-01 15:27:47 UTC  CROP  P15 P15_c04.jpg scan_box=1207,2261,1547,2339 size=700x161
2026-12-01 15:27:47 UTC  CROP  P13 P13_c02.jpg scan_box=1007,2152,1216,2266 size=700x382
2026-12-01 15:27:47 UTC  CROP  P03 P03_c02.jpg scan_box=284,418,353,495 size=627x700
2026-12-01 15:27:47 UTC  CROP  P05 P05_c02.jpg scan_box=263,855,1552,1051 size=700x106
2026-12-01 15:28:12 UTC  READINGS  places=10 letters=14 seen_sha256=2ff894b8646ed62422d9f6372f7030a6ceaad85055f1bbf4860f90c83c9f7c77
2026-12-01 15:28:58 UTC  CROP  P11 P11_c02.jpg scan_box=968,1973,1136,2074 size=700x421
2026-12-01 15:28:58 UTC  CROP  P10 P10_c02.jpg scan_box=912,1883,1091,1972 size=700x348
2026-12-01 15:28:58 UTC  CROP  P15 P15_c05.jpg scan_box=883,2283,1037,2342 size=700x268
2026-12-01 15:28:58 UTC  CROP  P08 P08_c06.jpg scan_box=699,1629,858,1721 size=700x405 on=G03
2026-12-01 15:28:58 UTC  CROP  P12 P12_c05.jpg scan_box=1017,2067,1140,2153 size=700x489 on=G04
2026-12-01 15:28:58 UTC  CROP  P07 P07_c02.jpg scan_box=1209,1458,1425,1557 size=700x321 on=G03
2026-12-01 15:28:58 UTC  CROP  P15 P15_c06.jpg scan_box=1195,2267,1546,2343 size=700x152 on=G04
2026-12-01 15:29:57 UTC  APPLY  places=10 changed=3 page_sha256=3969e9c2023e5fac35b494bfa1e0175c27a4be4e13e6e8a784adb6e8b64efeaf answers_sha256=8c1287d51a85ae442364ad6e08d4eeabebf3714242afc38d1352afc06850ed30 unknown_commands=0
2026-12-01 15:30:26 UTC  DONE  all conditions hold
```
