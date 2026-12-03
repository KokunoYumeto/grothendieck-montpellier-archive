# How the run worked: Q156x7_21_156-7_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_21_156-7_112

Page: cote 156-7, scan 112. Written by tools/done.py from out/progress.log, 2026-12-03 12:15:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 10 |
| open | 11 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 11 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:04:28 UTC  PLACES  places=30 pictures=5 his=8 placed_by_map=33
2026-12-03 12:06:02 UTC  CROP  P01 P01_c01.jpg scan_box=451,102,713,229 size=700x339
2026-12-03 12:06:02 UTC  CROP  P02 P02_c01.jpg scan_box=1085,136,1167,220 size=683x700
2026-12-03 12:06:02 UTC  CROP  P03 P03_c01.jpg scan_box=293,444,1081,532 size=700x78
2026-12-03 12:06:03 UTC  CROP  P04 P04_c01.jpg scan_box=705,502,886,569 size=700x259
2026-12-03 12:06:03 UTC  CROP  P05 P05_c01.jpg scan_box=305,625,456,724 size=700x459
2026-12-03 12:06:03 UTC  CROP  P06 P06_c01.jpg scan_box=493,562,804,713 size=700x340
2026-12-03 12:06:03 UTC  CROP  P08 P08_c01.jpg scan_box=980,613,1360,689 size=700x140
2026-12-03 12:06:03 UTC  CROP  P09 P09_c01.jpg scan_box=309,751,470,841 size=700x391
2026-12-03 12:06:03 UTC  CROP  P10 P10_c01.jpg scan_box=733,697,993,825 size=700x345
2026-12-03 12:06:04 UTC  CROP  P14 P14_c01.jpg scan_box=308,1040,417,1137 size=700x623
2026-12-03 12:06:04 UTC  CROP  P15 P15_c01.jpg scan_box=304,1157,777,1258 size=700x149
2026-12-03 12:06:04 UTC  CROP  P16 P16_c01.jpg scan_box=790,1129,1404,1232 size=700x117
2026-12-03 12:06:04 UTC  CROP  P17 P17_c01.jpg scan_box=304,1264,639,1357 size=700x194
2026-12-03 12:06:04 UTC  CROP  P18 P18_c01.jpg scan_box=1103,1242,1384,1331 size=700x222
2026-12-03 12:06:04 UTC  CROP  P19 P19_c01.jpg scan_box=1375,1232,1561,1319 size=700x327
2026-12-03 12:06:05 UTC  CROP  P20 P20_c01.jpg scan_box=298,1351,692,1442 size=700x162
2026-12-03 12:06:05 UTC  CROP  P21 P21_c01.jpg scan_box=1236,1347,1601,1428 size=700x155
2026-12-03 12:06:05 UTC  CROP  P22 P22_c01.jpg scan_box=302,1417,895,1521 size=700x123
2026-12-03 12:06:05 UTC  CROP  P23 P23_c01.jpg scan_box=891,1417,1521,1567 size=700x167
2026-12-03 12:06:05 UTC  CROP  P25 P25_c01.jpg scan_box=1165,1585,1460,1668 size=700x197
2026-12-03 12:06:05 UTC  CROP  P26 P26_c01.jpg scan_box=744,1639,1204,1743 size=700x158
2026-12-03 12:06:05 UTC  CROP  P27 P27_c01.jpg scan_box=1210,1567,1652,1672 size=700x166
2026-12-03 12:06:06 UTC  CROP  P28 P28_c01.jpg scan_box=348,1891,577,2132 size=665x700
2026-12-03 12:06:06 UTC  CROP  P29 P29_c01.jpg scan_box=586,1883,821,1999 size=700x346
2026-12-03 12:06:06 UTC  CROP  P29 P29_c02.jpg scan_box=855,1782,1408,1995 size=700x270
2026-12-03 12:06:06 UTC  CROP  P30 P30_c01.jpg scan_box=1208,1803,1652,1993 size=700x300
2026-12-03 12:06:06 UTC  CROP  P30 P30_c02.jpg scan_box=334,1980,813,2160 size=700x263
2026-12-03 12:06:06 UTC  CROP  P31 P31_c01.jpg scan_box=841,2107,1384,2237 size=700x168
2026-12-03 12:06:07 UTC  CROP  P32 P32_c01.jpg scan_box=712,2202,907,2279 size=700x276
2026-12-03 12:06:07 UTC  CROP  P33 P33_c01.jpg scan_box=921,2191,1217,2274 size=700x196
2026-12-03 12:06:07 UTC  CROP  P34 P34_c01.jpg scan_box=6,776,315,1178 size=538x700 on=G03
2026-12-03 12:06:07 UTC  CROP  P35 P35_c01.jpg scan_box=10,1058,343,1470 size=566x700 on=G03
2026-12-03 12:07:36 UTC  CROP  P19 P19_c02.jpg scan_box=1042,1171,1579,1355 size=700x240
2026-12-03 12:07:36 UTC  CROP  P25 P25_c02.jpg scan_box=1151,1500,1497,1595 size=700x192
2026-12-03 12:07:36 UTC  CROP  P35 P35_c02.jpg scan_box=22,1002,351,1539 size=429x700 on=G03
2026-12-03 12:08:59 UTC  READINGS  places=30 letters=58 seen_sha256=68298777e3ebd939fb9c4e1ed3849ac4e38d9c87100298bec5a6afd4eb279c0b
2026-12-03 12:10:27 UTC  CROP  X01 X01_c01.jpg scan_box=802,484,891,574 size=692x700 on=G02
2026-12-03 12:15:34 UTC  APPLY  places=30 changed=12 page_sha256=04e0209728bdccd16f29c9a49391e746cbf78e815e821c44d2389c4e84608abd answers_sha256=3a55f078c199a874d2962668e56599d2c8b6f15856a396fa206b4cff0db528de unknown_commands=0
2026-12-03 12:15:34 UTC  DONE  all conditions hold
```
