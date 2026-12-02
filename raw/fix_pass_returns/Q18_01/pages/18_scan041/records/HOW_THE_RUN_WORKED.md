# How the run worked: Q18_01_18_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_01_18_041

Page: cote 18, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 09:39:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:20:58 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=24
2026-12-02 09:21:52 UTC  CROP  P01 P01_c01.jpg scan_box=529,151,782,237 size=700x238
2026-12-02 09:21:52 UTC  CROP  P01 P01_c02.jpg scan_box=930,116,1138,241 size=700x421
2026-12-02 09:21:52 UTC  CROP  P02 P02_c01.jpg scan_box=615,328,1001,430 size=700x185
2026-12-02 09:21:52 UTC  CROP  P02 P02_c02.jpg scan_box=1047,315,1426,416 size=700x187
2026-12-02 09:21:53 UTC  CROP  P04 P04_c01.jpg scan_box=579,580,777,692 size=700x396
2026-12-02 09:21:53 UTC  CROP  P04 P04_c02.jpg scan_box=901,555,1200,661 size=700x248
2026-12-02 09:21:53 UTC  CROP  P04 P04_c03.jpg scan_box=1492,540,1675,643 size=700x394
2026-12-02 09:21:53 UTC  CROP  P05 P05_c01.jpg scan_box=590,665,1327,772 size=700x102
2026-12-02 09:21:53 UTC  CROP  P06 P06_c01.jpg scan_box=1301,650,1464,723 size=700x313
2026-12-02 09:21:53 UTC  CROP  P09 P09_c01.jpg scan_box=599,925,675,973 size=700x442
2026-12-02 09:21:54 UTC  CROP  P10 P10_c01.jpg scan_box=535,989,747,1081 size=700x304
2026-12-02 09:21:54 UTC  CROP  P10 P10_c02.jpg scan_box=899,965,1156,1052 size=700x237
2026-12-02 09:21:54 UTC  CROP  P10 P10_c03.jpg scan_box=1203,943,1416,1050 size=700x352
2026-12-02 09:21:54 UTC  CROP  P11 P11_c01.jpg scan_box=612,1081,1107,1162 size=700x115
2026-12-02 09:21:54 UTC  CROP  P12 P12_c01.jpg scan_box=670,1149,1151,1226 size=700x112
2026-12-02 09:21:54 UTC  CROP  P14 P14_c01.jpg scan_box=779,1174,1021,1291 size=700x338
2026-12-02 09:21:54 UTC  CROP  P15 P15_c01.jpg scan_box=1304,1178,1561,1266 size=700x240
2026-12-02 09:21:55 UTC  CROP  P16 P16_c01.jpg scan_box=713,1408,1036,1508 size=700x217
2026-12-02 09:21:55 UTC  CROP  P16 P16_c02.jpg scan_box=1247,1364,1500,1464 size=700x277
2026-12-02 09:21:55 UTC  CROP  P18 P18_c01.jpg scan_box=685,1509,932,1597 size=700x249
2026-12-02 09:21:55 UTC  CROP  P19 P19_c01.jpg scan_box=1210,1499,1355,1562 size=700x304
2026-12-02 09:21:55 UTC  CROP  P20 P20_c01.jpg scan_box=917,1589,1048,1694 size=700x561
2026-12-02 09:21:55 UTC  CROP  P21 P21_c01.jpg scan_box=566,1702,929,1814 size=700x216
2026-12-02 09:21:56 UTC  CROP  P21 P21_c02.jpg scan_box=1212,1753,1376,1826 size=700x312
2026-12-02 09:21:56 UTC  CROP  P22 P22_c01.jpg scan_box=340,1844,433,1914 size=700x527
2026-12-02 09:29:00 UTC  CROP  P17 P17_c01.jpg scan_box=428,1514,672,1611 size=700x278
2026-12-02 09:29:00 UTC  CROP  P12 P12_c02.jpg scan_box=873,1126,1087,1205 size=700x258 on=G02
2026-12-02 09:29:01 UTC  READINGS  places=22 letters=43 seen_sha256=abdbf86d5f23a6cbeb43c2a2e012592ccc2fba031a15e3c4acaf5866fa83d40f
2026-12-02 09:29:46 UTC  CROP  X01 X01_c01.jpg scan_box=284,1506,682,1621 size=700x202 on=G03
2026-12-02 09:29:46 UTC  CROP  P11 P11_c02.jpg scan_box=259,1097,755,1185 size=700x124 on=G02
2026-12-02 09:31:45 UTC  APPLY  places=22 changed=8 page_sha256=670e427f3f6afc029937601ac643f0f3b5f64303b1f2dbc8854921637a04f962 answers_sha256=3883831fbfeb1fbbee80bb85749d0c03ef8666af637335979b4871efa62a2c85 unknown_commands=0
2026-12-02 09:31:45 UTC  DONE  all conditions hold
2026-12-02 09:39:21 UTC  DONE  all conditions hold
```
