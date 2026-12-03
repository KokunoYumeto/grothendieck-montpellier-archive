# How the run worked: Q156x7_10_156-7_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_10_156-7_057

Page: cote 156-7, scan 57. Written by tools/done.py from out/progress.log, 2026-12-03 09:10:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 11 |
| open | 7 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 7 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:03:03 UTC  PLACES  places=26 pictures=6 his=1 placed_by_map=34
2026-12-03 09:04:23 UTC  CROP  P01 P01_c01.jpg scan_box=293,65,376,148 size=700x700
2026-12-03 09:04:24 UTC  CROP  P02 P02_c01.jpg scan_box=827,57,996,136 size=700x327
2026-12-03 09:04:24 UTC  CROP  P05 P05_c01.jpg scan_box=755,402,889,472 size=700x366
2026-12-03 09:04:24 UTC  CROP  P06 P06_c01.jpg scan_box=637,529,792,600 size=700x321
2026-12-03 09:04:24 UTC  CROP  P07 P07_c01.jpg scan_box=943,517,1070,588 size=700x391
2026-12-03 09:04:24 UTC  CROP  P08 P08_c01.jpg scan_box=1266,438,1669,554 size=700x201
2026-12-03 09:04:24 UTC  CROP  P09 P09_c01.jpg scan_box=664,702,750,768 size=700x537
2026-12-03 09:04:24 UTC  CROP  P10 P10_c01.jpg scan_box=857,644,1242,760 size=700x211
2026-12-03 09:04:25 UTC  CROP  P10 P10_c02.jpg scan_box=1390,630,1598,710 size=700x269
2026-12-03 09:04:25 UTC  CROP  P11 P11_c01.jpg scan_box=778,916,1034,995 size=700x216
2026-12-03 09:04:25 UTC  CROP  P12 P12_c01.jpg scan_box=1118,899,1323,996 size=700x331
2026-12-03 09:04:25 UTC  CROP  P14 P14_c01.jpg scan_box=1235,983,1370,1072 size=700x461
2026-12-03 09:04:25 UTC  CROP  P15 P15_c01.jpg scan_box=1074,1075,1348,1172 size=700x248
2026-12-03 09:04:25 UTC  CROP  P16 P16_c01.jpg scan_box=692,1281,800,1349 size=700x441
2026-12-03 09:04:25 UTC  CROP  P21 P21_c01.jpg scan_box=1238,1334,1337,1420 size=700x608
2026-12-03 09:04:26 UTC  CROP  P23 P23_c01.jpg scan_box=1216,1412,1486,1499 size=700x226
2026-12-03 09:04:26 UTC  CROP  P27 P27_c01.jpg scan_box=279,1698,397,1784 size=700x510
2026-12-03 09:04:26 UTC  CROP  P28 P28_c01.jpg scan_box=993,1661,1189,1745 size=700x300 on=G05
2026-12-03 09:04:26 UTC  CROP  P29 P29_c01.jpg scan_box=1192,1645,1505,1740 size=700x212 on=G05
2026-12-03 09:04:26 UTC  CROP  P30 P30_c01.jpg scan_box=1347,1738,1438,1809 size=700x546 on=G05
2026-12-03 09:04:26 UTC  CROP  P31 P31_c01.jpg scan_box=1428,1705,1611,1784 size=700x302 on=G05
2026-12-03 09:04:27 UTC  CROP  P32 P32_c01.jpg scan_box=304,1866,573,1943 size=700x200 on=G05
2026-12-03 09:04:27 UTC  CROP  P33 P33_c01.jpg scan_box=709,1903,886,1997 size=700x372
2026-12-03 09:04:27 UTC  CROP  P34 P34_c01.jpg scan_box=736,2189,924,2263 size=700x276
2026-12-03 09:06:12 UTC  CROP  P23 P23_c02.jpg scan_box=1379,1398,1525,1480 size=700x393
2026-12-03 09:06:13 UTC  CROP  P29 P29_c02.jpg scan_box=1390,1644,1517,1724 size=700x441 on=G05
2026-12-03 09:06:13 UTC  CROP  P03 P03_c01.jpg scan_box=737,135,861,217 size=700x463
2026-12-03 09:07:03 UTC  READINGS  places=26 letters=46 seen_sha256=bafeb5e425fa9924388c1ebf2b18deb3aac1ff0533863270b48db49358e3fb6b
2026-12-03 09:08:45 UTC  CROP  X01 X01_c01.jpg scan_box=987,2096,1154,2160 size=700x268 on=G06
2026-12-03 09:10:09 UTC  APPLY  places=26 changed=15 page_sha256=c6c39c9eb14a31b52a2d76e0aa1ed16b404e8ca9ee1effad6d29ffd18f6bbc73 answers_sha256=2bff39aa38a3fae12d0a82a412168f3f2b518d25bdf8c68e9b30e1c6cb6ac0b8 unknown_commands=0
2026-12-03 09:10:09 UTC  DONE  all conditions hold
```
