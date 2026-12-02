# How the run worked: P79_02_79_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_02_79_132

Page: cote 79, scan 132. Written by tools/done.py from out/progress.log, 2026-12-02 08:24:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:07:08 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=21
2026-12-02 08:09:52 UTC  CROP  P01 P01_c01.jpg scan_box=295,43,913,147 size=700x118
2026-12-02 08:09:53 UTC  CROP  P03 P03_c01.jpg scan_box=542,140,701,246 size=700x467
2026-12-02 08:09:53 UTC  CROP  P04 P04_c01.jpg scan_box=787,145,891,234 size=700x599
2026-12-02 08:09:53 UTC  CROP  P05 P05_c01.jpg scan_box=1403,127,1673,254 size=700x329
2026-12-02 08:09:53 UTC  CROP  P08 P08_c01.jpg scan_box=645,471,1228,725 size=700x305 on=G02
2026-12-02 08:09:53 UTC  CROP  P09 P09_c01.jpg scan_box=648,753,1171,1022 size=700x360
2026-12-02 08:09:53 UTC  CROP  P09 P09_c02.jpg scan_box=1167,814,1683,991 size=700x240
2026-12-02 08:09:53 UTC  CROP  P10 P10_c01.jpg scan_box=441,1023,579,1118 size=700x482 on=G03
2026-12-02 08:09:54 UTC  CROP  P11 P11_c01.jpg scan_box=734,1005,1434,1152 size=700x147 on=G03
2026-12-02 08:09:54 UTC  CROP  P12 P12_c01.jpg scan_box=272,1138,602,1261 size=700x261
2026-12-02 08:09:54 UTC  CROP  P12 P12_c02.jpg scan_box=609,1120,1053,1258 size=700x218
2026-12-02 08:09:54 UTC  CROP  P12 P12_c03.jpg scan_box=1052,1113,1530,1246 size=700x195
2026-12-02 08:09:54 UTC  CROP  P13 P13_c01.jpg scan_box=490,1304,959,1401 size=700x145
2026-12-02 08:09:54 UTC  CROP  P14 P14_c01.jpg scan_box=506,1381,848,1471 size=700x184
2026-12-02 08:09:55 UTC  CROP  P15 P15_c01.jpg scan_box=1170,1276,1488,1396 size=700x264
2026-12-02 08:09:55 UTC  CROP  P17 P17_c01.jpg scan_box=861,1494,1342,1595 size=700x147
2026-12-02 08:09:55 UTC  CROP  P18 P18_c01.jpg scan_box=634,1604,1182,1813 size=700x267
2026-12-02 08:09:55 UTC  CROP  P18 P18_c02.jpg scan_box=1271,1604,1505,1692 size=700x263
2026-12-02 08:09:55 UTC  CROP  P18 P18_c03.jpg scan_box=301,1743,721,1834 size=700x152
2026-12-02 08:09:55 UTC  CROP  P20 P20_c01.jpg scan_box=631,1917,1203,2044 size=700x155
2026-12-02 08:09:56 UTC  CROP  P22 P22_c01.jpg scan_box=3,187,455,723 size=590x700 on=page.jpg
2026-12-02 08:09:56 UTC  CROP  P22 P22_c02.jpg scan_box=359,27,811,451 size=700x657 on=page.jpg
2026-12-02 08:09:56 UTC  CROP  P23 P23_c01.jpg scan_box=1222,447,1682,839 size=700x597 on=page.jpg
2026-12-02 08:09:56 UTC  CROP  P24 P24_c01.jpg scan_box=3,702,639,1006 size=700x335 on=page.jpg
2026-12-02 08:09:56 UTC  CROP  P24 P24_c02.jpg scan_box=3,922,691,1378 size=700x464 on=page.jpg
2026-12-02 08:09:56 UTC  CROP  P25 P25_c01.jpg scan_box=1214,1812,1682,2096 size=700x425 on=page.jpg
2026-12-02 08:12:59 UTC  CROP  P13 P13_c02.jpg scan_box=727,1322,833,1392 size=700x462
2026-12-02 08:12:59 UTC  CROP  P24 P24_c03.jpg scan_box=14,1113,338,1337 size=700x484 on=G03
2026-12-02 08:14:41 UTC  READINGS  places=22 letters=42 seen_sha256=59e58fecfd9c47491d905cc25ffdbb834cf40d70294f4602daf8c749d3770510
2026-12-02 08:20:54 UTC  APPLY  places=22 changed=13 page_sha256=cce8008568487f56314e7c64a5f18f9065a414a83e7cdfe96a1b16e0bd63be21 answers_sha256=39c73491383f3d43d8ecd2091b38a1e8138aa9c9a9e3020fe639077d916c801c unknown_commands=0
2026-12-02 08:20:54 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:22:16 UTC  CROP  X01 X01_c01.jpg scan_box=873,1226,993,1301 size=700x438 on=G03
2026-12-02 08:23:25 UTC  APPLY  places=22 changed=12 page_sha256=d03d184caf89b7692a757c957da7eac2d75880b23f6d6d914b826aae2e1ffc0d answers_sha256=39c73491383f3d43d8ecd2091b38a1e8138aa9c9a9e3020fe639077d916c801c unknown_commands=0
2026-12-02 08:23:25 UTC  DONE  all conditions hold
2026-12-02 08:24:48 UTC  DONE  all conditions hold
```
