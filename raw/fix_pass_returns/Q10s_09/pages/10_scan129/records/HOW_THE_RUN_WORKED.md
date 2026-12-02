# How the run worked: Q10s_09_10_129

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_09_10_129

Page: cote 10, scan 129. Written by tools/done.py from out/progress.log, 2026-12-02 15:48:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 7 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:37:26 UTC  PLACES  places=19 pictures=10 his=0 placed_by_map=35
2026-12-02 15:39:17 UTC  CROP  P01 P01_c01.jpg scan_box=838,137,1166,202 size=700x139 on=page.jpg
2026-12-02 15:39:18 UTC  CROP  P02 P02_c01.jpg scan_box=932,224,1013,278 size=700x467
2026-12-02 15:39:18 UTC  CROP  P03 P03_c01.jpg scan_box=677,292,889,352 size=700x198
2026-12-02 15:39:18 UTC  CROP  P04 P04_c01.jpg scan_box=688,368,737,410 size=700x600
2026-12-02 15:39:18 UTC  CROP  P08 P08_c01.jpg scan_box=1477,501,1534,553 size=700x639
2026-12-02 15:39:18 UTC  CROP  P12 P12_c01.jpg scan_box=1112,608,1518,688 size=700x138
2026-12-02 15:39:18 UTC  CROP  P14 P14_c01.jpg scan_box=470,685,571,775 size=700x624
2026-12-02 15:39:18 UTC  CROP  P20 P20_c01.jpg scan_box=386,1143,468,1187 size=700x376
2026-12-02 15:39:19 UTC  CROP  P23 P23_c01.jpg scan_box=1366,1347,1461,1402 size=700x405
2026-12-02 15:39:19 UTC  CROP  P28 P28_c01.jpg scan_box=1500,1565,1569,1612 size=700x477
2026-12-02 15:39:19 UTC  CROP  P29 P29_c01.jpg scan_box=247,1700,371,1753 size=700x299
2026-12-02 15:39:19 UTC  CROP  P33 P33_c01.jpg scan_box=236,1947,709,2001 size=700x80
2026-12-02 15:39:19 UTC  CROP  P34 P34_c01.jpg scan_box=796,2018,960,2077 size=700x252
2026-12-02 15:39:20 UTC  CROP  P35 P35_c01.jpg scan_box=1032,2045,1156,2082 size=700x209
2026-12-02 15:39:20 UTC  CROP  P36 P36_c01.jpg scan_box=34,7,263,99 size=700x281 on=page.jpg
2026-12-02 15:39:20 UTC  CROP  P37 P37_c01.jpg scan_box=7,689,328,1216 size=426x700 on=page.jpg
2026-12-02 15:39:20 UTC  CROP  P39 P39_c01.jpg scan_box=7,1185,309,1563 size=559x700 on=page.jpg
2026-12-02 15:39:20 UTC  CROP  P40 P40_c01.jpg scan_box=7,1490,320,1841 size=624x700 on=page.jpg
2026-12-02 15:39:20 UTC  CROP  P41 P41_c01.jpg scan_box=7,1760,324,2100 size=653x700 on=page.jpg
2026-12-02 15:40:07 UTC  CROP  P36 P36_c02.jpg scan_box=1158,87,1673,191 size=700x141 on=page.jpg
2026-12-02 15:40:08 UTC  CROP  P39 P39_c02.jpg scan_box=7,1128,328,1513 size=584x700 on=page.jpg
2026-12-02 15:40:08 UTC  CROP  P40 P40_c02.jpg scan_box=7,1402,373,1704 size=700x578 on=page.jpg
2026-12-02 15:40:08 UTC  CROP  P33 P33_c02.jpg scan_box=213,1795,816,1902 size=700x124 on=page.jpg
2026-12-02 15:41:49 UTC  READINGS  places=19 letters=23 seen_sha256=62f5c7f78ac790c5625918520205deca06e20b6003ea802dfdce685645a58dfb
2026-12-02 15:44:28 UTC  CROP  X01 X01_c01.jpg scan_box=464,144,697,210 size=700x198 on=page.jpg
2026-12-02 15:44:28 UTC  CROP  X99 X99_c01.jpg scan_box=1306,287,1489,345 size=700x222 on=G02
2026-12-02 15:45:06 UTC  CROP  X98 X98_c01.jpg scan_box=705,152,850,210 size=700x280 on=page.jpg
2026-12-02 15:48:55 UTC  APPLY  places=19 changed=8 page_sha256=e72e8320e186ca0ca23d8c3369b858f6cb50fb98e5abd6b8f37dbf949fbee4b4 answers_sha256=2c0591c612b59017eebb3807bba78752172075f9d4a8c635ad97f4a89e3ed3e6 unknown_commands=0
2026-12-02 15:48:55 UTC  DONE  all conditions hold
```
