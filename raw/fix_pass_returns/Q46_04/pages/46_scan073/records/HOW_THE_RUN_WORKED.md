# How the run worked: Q46_04_46_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_04_46_073

Page: cote 46, scan 73. Written by tools/done.py from out/progress.log, 2026-12-03 12:12:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:06:53 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=26
2026-12-03 12:07:59 UTC  CROP  P01 P01_c01.jpg scan_box=1140,67,1239,156 size=700x629
2026-12-03 12:07:59 UTC  CROP  P05 P05_c01.jpg scan_box=514,408,776,505 size=700x259
2026-12-03 12:07:59 UTC  CROP  P06 P06_c01.jpg scan_box=732,525,1055,602 size=700x167
2026-12-03 12:07:59 UTC  CROP  P09 P09_c01.jpg scan_box=1297,593,1493,685 size=700x329
2026-12-03 12:08:00 UTC  CROP  P13 P13_c01.jpg scan_box=1370,771,1666,843 size=700x170
2026-12-03 12:08:00 UTC  CROP  P16 P16_c01.jpg scan_box=1106,989,1333,1081 size=700x284
2026-12-03 12:08:00 UTC  CROP  P17 P17_c01.jpg scan_box=245,1082,715,1203 size=700x180
2026-12-03 12:08:00 UTC  CROP  P18 P18_c01.jpg scan_box=912,1074,1302,1188 size=700x205
2026-12-03 12:08:00 UTC  CROP  P19 P19_c01.jpg scan_box=1329,1098,1486,1174 size=700x339
2026-12-03 12:08:00 UTC  CROP  P20 P20_c01.jpg scan_box=269,1237,941,1371 size=700x140
2026-12-03 12:08:00 UTC  CROP  P20 P20_c02.jpg scan_box=939,1235,1571,1344 size=700x121
2026-12-03 12:08:01 UTC  CROP  P21 P21_c01.jpg scan_box=266,1373,704,1535 size=700x259
2026-12-03 12:08:01 UTC  CROP  P22 P22_c01.jpg scan_box=366,1514,1112,1637 size=700x115
2026-12-03 12:08:01 UTC  CROP  P22 P22_c02.jpg scan_box=1048,1620,1458,1725 size=700x179
2026-12-03 12:08:01 UTC  CROP  P22 P22_c03.jpg scan_box=495,1859,855,1986 size=700x247
2026-12-03 12:08:01 UTC  CROP  P24 P24_c01.jpg scan_box=500,2117,697,2222 size=700x373
2026-12-03 12:08:01 UTC  CROP  P25 P25_c01.jpg scan_box=702,2105,1291,2201 size=700x114
2026-12-03 12:08:01 UTC  CROP  P27 P27_c01.jpg scan_box=20,32,270,487 size=385x700
2026-12-03 12:09:00 UTC  CROP  P22 P22_c04.jpg scan_box=1363,1826,1668,1931 size=700x241
2026-12-03 12:09:37 UTC  READINGS  places=17 letters=30 seen_sha256=afc6ba63638bd21a76a3c247ed8ac5e5e48ecc810597992228f79c02ce9bbb61
2026-12-03 12:12:46 UTC  APPLY  places=17 changed=6 page_sha256=b2076b1a26b6489435bb57dc5c2b2a856775bda29a4d74fdfbd521a5c8681802 answers_sha256=b1996cab470d98ba714086f0b67deb7e1bdb313cc1d7025c3177d4b323260d4c unknown_commands=0
2026-12-03 12:12:46 UTC  DONE  all conditions hold
```
