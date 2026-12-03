# How the run worked: Q29_28_29_186

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_28_29_186

Page: cote 29, scan 186. Written by tools/done.py from out/progress.log, 2026-12-03 15:10:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:00:58 UTC  PLACES  places=26 pictures=4 his=0 placed_by_map=31
2026-12-03 15:02:00 UTC  CROP  P02 P02_c01.jpg scan_box=1136,94,1406,167 size=700x189
2026-12-03 15:02:01 UTC  CROP  P03 P03_c01.jpg scan_box=287,201,603,267 size=700x146
2026-12-03 15:02:01 UTC  CROP  P04 P04_c01.jpg scan_box=877,189,1142,266 size=700x203
2026-12-03 15:02:01 UTC  CROP  P05 P05_c01.jpg scan_box=650,267,1043,381 size=700x203
2026-12-03 15:02:01 UTC  CROP  P06 P06_c01.jpg scan_box=299,385,648,455 size=700x140
2026-12-03 15:02:02 UTC  CROP  P07 P07_c01.jpg scan_box=1142,347,1423,444 size=700x242
2026-12-03 15:02:02 UTC  CROP  P08 P08_c01.jpg scan_box=1468,360,1523,460 size=385x700
2026-12-03 15:02:02 UTC  CROP  P09 P09_c01.jpg scan_box=484,573,581,672 size=686x700
2026-12-03 15:02:02 UTC  CROP  P10 P10_c01.jpg scan_box=700,487,930,727 size=671x700 on=G01
2026-12-03 15:02:03 UTC  CROP  P10 P10_c02.jpg scan_box=927,485,1125,725 size=578x700 on=G01
2026-12-03 15:02:03 UTC  CROP  P11 P11_c01.jpg scan_box=694,735,997,827 size=700x213
2026-12-03 15:02:03 UTC  CROP  P12 P12_c01.jpg scan_box=1096,728,1390,810 size=700x195
2026-12-03 15:02:03 UTC  CROP  P14 P14_c01.jpg scan_box=320,938,602,1022 size=700x209
2026-12-03 15:02:03 UTC  CROP  P15 P15_c01.jpg scan_box=955,918,1254,1008 size=700x211
2026-12-03 15:02:55 UTC  CROP  P17 P17_c01.jpg scan_box=348,1120,852,1211 size=700x126
2026-12-03 15:02:55 UTC  CROP  P18 P18_c01.jpg scan_box=771,1183,1119,1254 size=700x143
2026-12-03 15:02:55 UTC  CROP  P19 P19_c01.jpg scan_box=352,1311,472,1361 size=700x292
2026-12-03 15:02:56 UTC  CROP  P20 P20_c01.jpg scan_box=680,1257,1359,1355 size=700x101
2026-12-03 15:02:56 UTC  CROP  P21 P21_c01.jpg scan_box=1360,1218,1668,1297 size=700x180
2026-12-03 15:02:56 UTC  CROP  P22 P22_c01.jpg scan_box=795,1331,1174,1436 size=700x194
2026-12-03 15:02:56 UTC  CROP  P23 P23_c01.jpg scan_box=881,1449,1297,1521 size=700x121
2026-12-03 15:02:56 UTC  CROP  P24 P24_c01.jpg scan_box=1055,1696,1286,1767 size=700x215
2026-12-03 15:02:57 UTC  CROP  P26 P26_c01.jpg scan_box=1420,1685,1627,1747 size=700x210
2026-12-03 15:02:57 UTC  CROP  P28 P28_c01.jpg scan_box=1358,1773,1582,1848 size=700x234
2026-12-03 15:02:57 UTC  CROP  P29 P29_c01.jpg scan_box=802,1873,1338,1979 size=700x138
2026-12-03 15:02:57 UTC  CROP  P30 P30_c01.jpg scan_box=1332,1946,1473,2006 size=700x298
2026-12-03 15:02:57 UTC  CROP  P31 P31_c01.jpg scan_box=976,2058,1172,2119 size=700x218
2026-12-03 15:04:18 UTC  READINGS  places=26 letters=51 seen_sha256=d16ccbb242790878f6c8f8fa64bfbf1789eee345554525eb7c8988b520ff45fe
2026-12-03 15:05:49 UTC  CROP  P11 P11_c02.jpg scan_box=693,746,783,800 size=700x420
2026-12-03 15:05:49 UTC  CROP  P12 P12_c02.jpg scan_box=1096,734,1175,795 size=700x541
2026-12-03 15:05:49 UTC  CROP  X01 X01_c01.jpg scan_box=501,1115,857,1209 size=700x185 on=G03
2026-12-03 15:05:50 UTC  CROP  X02 X02_c01.jpg scan_box=824,918,935,992 size=700x467 on=G02
2026-12-03 15:10:22 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 15:10:49 UTC  APPLY  places=26 changed=14 page_sha256=108448502db9175bd341a7ef58a2811b12b51a3e41e51cf582caaec358c98ff7 answers_sha256=8637b8d2f1ff49054d557612236ada97f8237d8b911905d411da45db93436162 unknown_commands=0
2026-12-03 15:10:50 UTC  DONE  all conditions hold
```
