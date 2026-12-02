# How the run worked: Q129_01_129_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q129_01_129_110

Page: cote 129, scan 110. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:13 UTC  PLACES  places=20 pictures=4 his=8 placed_by_map=23
2026-12-02 08:50:19 UTC  CROP  P01 P01_c01.jpg scan_box=104,153,279,237 size=700x336
2026-12-02 08:50:19 UTC  CROP  P02 P02_c01.jpg scan_box=202,147,432,244 size=700x295
2026-12-02 08:50:19 UTC  CROP  P03 P03_c01.jpg scan_box=510,169,687,244 size=700x297
2026-12-02 08:50:19 UTC  CROP  P04 P04_c01.jpg scan_box=1099,53,1443,187 size=700x273 on=page.jpg
2026-12-02 08:50:19 UTC  CROP  P05 P05_c01.jpg scan_box=987,154,1365,264 size=700x204
2026-12-02 08:50:20 UTC  CROP  P07 P07_c01.jpg scan_box=1020,691,1531,845 size=700x211
2026-12-02 08:50:20 UTC  CROP  P08 P08_c01.jpg scan_box=731,1006,1272,1090 size=700x109
2026-12-02 08:50:20 UTC  CROP  P10 P10_c01.jpg scan_box=733,1085,1316,1162 size=700x92
2026-12-02 08:50:20 UTC  CROP  P11 P11_c01.jpg scan_box=1247,1136,1432,1215 size=700x299
2026-12-02 08:50:20 UTC  CROP  P12 P12_c01.jpg scan_box=1520,1120,1633,1203 size=700x514
2026-12-02 08:50:20 UTC  CROP  P15 P15_c01.jpg scan_box=624,1247,910,1336 size=700x218
2026-12-02 08:50:21 UTC  CROP  P16 P16_c01.jpg scan_box=913,1295,1170,1383 size=700x240
2026-12-02 08:50:21 UTC  CROP  P17 P17_c01.jpg scan_box=1306,1280,1436,1356 size=700x409
2026-12-02 08:50:21 UTC  CROP  P18 P18_c01.jpg scan_box=690,1370,1014,1486 size=700x251
2026-12-02 08:50:21 UTC  CROP  P19 P19_c01.jpg scan_box=446,1490,687,1572 size=700x238
2026-12-02 08:50:21 UTC  CROP  P20 P20_c01.jpg scan_box=671,1436,1112,1563 size=700x202
2026-12-02 08:50:21 UTC  CROP  P21 P21_c01.jpg scan_box=249,1586,451,1668 size=700x284
2026-12-02 08:50:21 UTC  CROP  P22 P22_c01.jpg scan_box=620,1547,1125,1642 size=700x132
2026-12-02 08:50:22 UTC  CROP  P24 P24_c01.jpg scan_box=1243,1843,1601,1941 size=700x192
2026-12-02 08:50:22 UTC  CROP  P24 P24_c02.jpg scan_box=448,1953,1221,2057 size=700x94
2026-12-02 08:52:37 UTC  READINGS  places=20 letters=40 seen_sha256=697e9fcacd876718c69987b11102b46e4758cf02c98eee270ebc8e93320c828d
2026-12-02 08:54:02 UTC  CROP  P07 P07_c02.jpg scan_box=1018,775,1420,846 size=700x124
2026-12-02 08:54:03 UTC  CROP  P18 P18_c02.jpg scan_box=750,1393,811,1476 size=514x700
2026-12-02 08:57:12 UTC  APPLY  places=20 changed=12 page_sha256=fc82df1a9e78ea9912b8574457307f18ad00f704ebc47049a45e9ffc5f18df49 answers_sha256=4c3bcfa280a1b30d04a15fc6845b67e84c106001d7dfbfa30c94316681f2045e unknown_commands=0
2026-12-02 08:57:12 UTC  DONE  all conditions hold
2026-12-02 09:12:02 UTC  DONE  all conditions hold
```
