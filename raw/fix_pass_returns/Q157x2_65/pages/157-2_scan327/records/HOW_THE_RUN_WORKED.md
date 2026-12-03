# How the run worked: Q157x2_65_157-2_327

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_65_157-2_327

Page: cote 157-2, scan 327. Written by tools/done.py from out/progress.log, 2026-12-03 16:11:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: P04 (none (G01 x0.93)).

## The log

```
2026-12-03 15:53:06 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=32
2026-12-03 15:55:43 UTC  CROP  P02 P02_c01.jpg scan_box=546,167,627,233 size=700x570
2026-12-03 15:55:44 UTC  CROP  P03 P03_c01.jpg scan_box=331,245,529,323 size=700x276
2026-12-03 15:55:44 UTC  CROP  P06 P06_c01.jpg scan_box=741,503,952,582 size=700x262
2026-12-03 15:55:44 UTC  CROP  P08 P08_c01.jpg scan_box=1154,697,1523,780 size=700x157
2026-12-03 15:55:44 UTC  CROP  P09 P09_c01.jpg scan_box=567,788,907,909 size=700x249
2026-12-03 15:55:45 UTC  CROP  P09 P09_c02.jpg scan_box=910,777,1220,885 size=700x244
2026-12-03 15:55:45 UTC  CROP  P11 P11_c01.jpg scan_box=384,1113,498,1229 size=688x700
2026-12-03 15:55:45 UTC  CROP  P12 P12_c01.jpg scan_box=902,1091,1051,1170 size=700x371
2026-12-03 15:55:45 UTC  CROP  P13 P13_c01.jpg scan_box=1157,1063,1531,1147 size=700x157
2026-12-03 15:55:46 UTC  CROP  P16 P16_c01.jpg scan_box=1270,1176,1556,1247 size=700x174
2026-12-03 15:55:46 UTC  CROP  P17 P17_c01.jpg scan_box=269,1305,458,1373 size=700x252
2026-12-03 15:55:46 UTC  CROP  P19 P19_c01.jpg scan_box=925,1221,1371,1332 size=700x174
2026-12-03 15:55:46 UTC  CROP  P19 P19_c02.jpg scan_box=1371,1209,1621,1285 size=700x213
2026-12-03 15:55:46 UTC  CROP  P21 P21_c01.jpg scan_box=1555,1387,1645,1483 size=656x700
2026-12-03 15:55:47 UTC  CROP  P22 P22_c01.jpg scan_box=675,1497,1075,1573 size=700x133
2026-12-03 15:55:47 UTC  CROP  P22 P22_c02.jpg scan_box=859,1562,1419,1624 size=700x78
2026-12-03 15:55:47 UTC  CROP  P25 P25_c01.jpg scan_box=412,1799,650,1899 size=700x294
2026-12-03 15:55:47 UTC  CROP  P27 P27_c01.jpg scan_box=1374,1940,1663,2019 size=700x191
2026-12-03 15:55:48 UTC  CROP  P28 P28_c01.jpg scan_box=646,2045,827,2143 size=700x379
2026-12-03 15:55:48 UTC  CROP  P29 P29_c01.jpg scan_box=1450,1997,1666,2081 size=700x272
2026-12-03 15:55:48 UTC  CROP  P30 P30_c01.jpg scan_box=705,2118,833,2194 size=700x416
2026-12-03 15:55:48 UTC  CROP  P32 P32_c01.jpg scan_box=289,2265,611,2345 size=700x174
2026-12-03 15:58:38 UTC  READINGS  places=20 letters=20 seen_sha256=0647e4afd9af6a83ac1a53fb4c463e39ed466f556b22025ed0ea8029b4411780
2026-12-03 16:02:08 UTC  CROP  X01 X01_c01.jpg scan_box=678,241,846,331 size=700x375 on=G01
2026-12-03 16:02:08 UTC  CROP  X02 X02_c01.jpg scan_box=475,93,564,158 size=700x511 on=G01
2026-12-03 16:02:08 UTC  CROP  X03 X03_c01.jpg scan_box=1476,1869,1585,1941 size=700x462 on=G05
2026-12-03 16:07:02 UTC  APPLY  places=20 changed=16 page_sha256=bbf96f049fd6b0ac1b5830dbace47bd3ac9c420a09eaabff26bd4e75ae7a7bb1 answers_sha256=ff22a7afa445903f88ccdb08433a19309b5e92067180d0227b975d67f372e037 unknown_commands=0
2026-12-03 16:07:02 UTC  DONE  all conditions hold
2026-12-03 16:11:55 UTC  DONE  all conditions hold
```
