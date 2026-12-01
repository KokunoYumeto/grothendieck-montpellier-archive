# How the run worked: FIXA83_77_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA83_77_100

Page: cote 77, scan 100. Written by tools/done.py from out/progress.log, 2026-12-01 15:21:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:18:15 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=13
2026-12-01 15:18:33 UTC  CROP  P03 P03_c01.jpg scan_box=1023,82,1272,165 size=700x233
2026-12-01 15:18:33 UTC  CROP  P03 P03_c02.jpg scan_box=1247,80,1416,173 size=700x385
2026-12-01 15:18:33 UTC  CROP  P05 P05_c01.jpg scan_box=1535,109,1663,171 size=700x339
2026-12-01 15:18:33 UTC  CROP  P06 P06_c01.jpg scan_box=299,125,612,187 size=700x139
2026-12-01 15:18:33 UTC  CROP  P07 P07_c01.jpg scan_box=718,150,961,231 size=700x233
2026-12-01 15:18:33 UTC  CROP  P07 P07_c02.jpg scan_box=943,172,1213,237 size=700x169
2026-12-01 15:18:33 UTC  CROP  P09 P09_c01.jpg scan_box=811,244,1012,317 size=700x254
2026-12-01 15:18:33 UTC  CROP  P10 P10_c01.jpg scan_box=822,330,1249,419 size=700x146
2026-12-01 15:18:33 UTC  CROP  P11 P11_c01.jpg scan_box=251,416,508,495 size=700x215
2026-12-01 15:18:33 UTC  CROP  P11 P11_c02.jpg scan_box=529,420,688,503 size=700x365
2026-12-01 15:18:33 UTC  CROP  P13 P13_c01.jpg scan_box=1236,407,1658,501 size=700x156
2026-12-01 15:18:43 UTC  CROP  P13 P13_c02.jpg scan_box=1416,400,1590,485 size=700x342
2026-12-01 15:18:43 UTC  CROP  P14 P14_c01.jpg scan_box=225,637,548,793 size=700x338
2026-12-01 15:18:43 UTC  CROP  P14 P14_c02.jpg scan_box=450,747,700,837 size=700x252
2026-12-01 15:18:43 UTC  CROP  P14 P14_c03.jpg scan_box=725,653,911,743 size=700x339
2026-12-01 15:18:43 UTC  CROP  P14 P14_c04.jpg scan_box=1090,776,1285,863 size=700x312
2026-12-01 15:18:43 UTC  CROP  P16 P16_c01.jpg scan_box=597,863,1041,963 size=700x158
2026-12-01 15:18:44 UTC  CROP  P16 P16_c02.jpg scan_box=1224,870,1508,1002 size=700x325
2026-12-01 15:18:44 UTC  CROP  P16 P16_c03.jpg scan_box=745,1017,1162,1106 size=700x149
2026-12-01 15:18:44 UTC  CROP  P17 P17_c01.jpg scan_box=488,1101,809,1276 size=700x382
2026-12-01 15:18:44 UTC  CROP  P19 P19_c01.jpg scan_box=257,1336,737,1459 size=700x179
2026-12-01 15:18:55 UTC  CROP  P19 P19_c02.jpg scan_box=908,1272,1189,1488 size=700x538
2026-12-01 15:18:55 UTC  CROP  P19 P19_c03.jpg scan_box=1202,1337,1652,1412 size=700x117
2026-12-01 15:18:55 UTC  CROP  P19 P19_c04.jpg scan_box=243,1412,397,1549 size=700x623
2026-12-01 15:18:56 UTC  CROP  P19 P19_c05.jpg scan_box=382,1503,776,1581 size=700x139
2026-12-01 15:18:56 UTC  CROP  P19 P19_c06.jpg scan_box=796,1488,1219,1606 size=700x195
2026-12-01 15:18:56 UTC  CROP  P19 P19_c07.jpg scan_box=1220,1489,1560,1561 size=700x148
2026-12-01 15:18:56 UTC  CROP  P19 P19_c08.jpg scan_box=797,1588,1184,1698 size=700x199
2026-12-01 15:18:56 UTC  CROP  P19 P19_c09.jpg scan_box=1132,1584,1509,1694 size=700x204
2026-12-01 15:18:56 UTC  CROP  P20 P20_c01.jpg scan_box=242,1699,494,1796 size=700x269
2026-12-01 15:18:56 UTC  CROP  P14 P14_c05.jpg scan_box=225,728,583,840 size=700x219
2026-12-01 15:19:17 UTC  CROP  P03 P03_c03.jpg scan_box=1178,94,1253,144 size=700x467
2026-12-01 15:19:17 UTC  CROP  P06 P06_c02.jpg scan_box=349,122,541,180 size=700x211
2026-12-01 15:19:17 UTC  CROP  P07 P07_c03.jpg scan_box=844,158,946,236 size=700x535
2026-12-01 15:19:17 UTC  CROP  P13 P13_c03.jpg scan_box=1448,410,1527,466 size=700x496
2026-12-01 15:19:17 UTC  CROP  P17 P17_c02.jpg scan_box=539,1197,808,1272 size=700x195
2026-12-01 15:19:18 UTC  CROP  P19 P19_c10.jpg scan_box=1043,1404,1184,1479 size=700x372
2026-12-01 15:19:18 UTC  CROP  P19 P19_c11.jpg scan_box=558,1496,752,1568 size=700x260
2026-12-01 15:19:18 UTC  CROP  P19 P19_c12.jpg scan_box=935,1637,1103,1692 size=700x229
2026-12-01 15:19:44 UTC  READINGS  places=13 letters=22 seen_sha256=f35e5554d7ae71f12434417018e9a8da40a3ad714f67102ba9e4d0a06393f9d1
2026-12-01 15:21:38 UTC  APPLY  places=13 changed=7 page_sha256=1382ee8a6867a08f397a1036f6166a4ff4a39da612e055324d82836ee1fc9699 answers_sha256=9f43090d3a791fe6e357c5b24a2d65f4d5d5204c7b51298cfcd42ac41db29615 unknown_commands=0
2026-12-01 15:21:39 UTC  DONE  all conditions hold
```
