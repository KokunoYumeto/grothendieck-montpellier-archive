# How the run worked: Q1_37_1_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_37_1_010

Page: cote 1, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 09:13:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:37:36 UTC  PLACES  places=25 pictures=7 his=8 placed_by_map=35
2026-12-02 08:39:02 UTC  CROP  P01 P01_c01.jpg scan_box=533,47,1149,159 size=700x127 on=page.jpg
2026-12-02 08:39:02 UTC  CROP  P03 P03_c01.jpg scan_box=805,227,997,341 size=700x416
2026-12-02 08:39:03 UTC  CROP  P04 P04_c01.jpg scan_box=261,328,539,390 size=700x156
2026-12-02 08:39:03 UTC  CROP  P06 P06_c01.jpg scan_box=667,357,1108,437 size=700x127
2026-12-02 08:39:03 UTC  CROP  P09 P09_c01.jpg scan_box=1012,500,1253,612 size=700x325 on=G02
2026-12-02 08:39:03 UTC  CROP  P11 P11_c01.jpg scan_box=1172,806,1482,901 size=700x215
2026-12-02 08:39:03 UTC  CROP  P13 P13_c01.jpg scan_box=301,896,702,1008 size=700x196
2026-12-02 08:39:04 UTC  CROP  P14 P14_c01.jpg scan_box=697,983,1201,1070 size=700x121
2026-12-02 08:39:04 UTC  CROP  P14 P14_c02.jpg scan_box=1407,957,1689,1050 size=700x231
2026-12-02 08:39:04 UTC  CROP  P16 P16_c01.jpg scan_box=320,1108,604,1195 size=700x214
2026-12-02 08:39:04 UTC  CROP  P18 P18_c01.jpg scan_box=865,1088,1237,1169 size=700x152
2026-12-02 08:39:04 UTC  CROP  P19 P19_c01.jpg scan_box=1391,1085,1682,1161 size=700x183
2026-12-02 08:39:05 UTC  CROP  P20 P20_c01.jpg scan_box=1194,1143,1676,1245 size=700x148
2026-12-02 08:39:05 UTC  CROP  P21 P21_c01.jpg scan_box=307,1205,726,1296 size=700x152
2026-12-02 08:39:05 UTC  CROP  P24 P24_c01.jpg scan_box=695,1573,899,1675 size=700x350
2026-12-02 08:39:05 UTC  CROP  P24 P24_c02.jpg scan_box=1049,1559,1316,1677 size=700x309
2026-12-02 08:39:05 UTC  CROP  P26 P26_c01.jpg scan_box=498,2108,572,2203 size=545x700
2026-12-02 08:39:05 UTC  CROP  P28 P28_c01.jpg scan_box=388,2215,692,2329 size=700x262 on=G07
2026-12-02 08:39:06 UTC  CROP  P29 P29_c01.jpg scan_box=802,2243,1185,2293 size=700x91 on=G07
2026-12-02 08:39:06 UTC  CROP  P30 P30_c01.jpg scan_box=754,2266,1124,2337 size=700x134 on=G07
2026-12-02 08:39:06 UTC  CROP  P30 P30_c02.jpg scan_box=1130,2244,1746,2335 size=700x103 on=G07
2026-12-02 08:39:06 UTC  CROP  P31 P31_c01.jpg scan_box=986,2329,1405,2431 size=700x170 on=G07
2026-12-02 08:39:06 UTC  CROP  P31 P31_c02.jpg scan_box=1385,2326,1747,2433 size=700x207 on=G07
2026-12-02 08:39:07 UTC  CROP  P33 P33_c01.jpg scan_box=729,2454,1030,2525 size=700x165
2026-12-02 08:39:07 UTC  CROP  P35 P35_c01.jpg scan_box=957,2509,1070,2574 size=700x403
2026-12-02 08:39:07 UTC  CROP  P36 P36_c01.jpg scan_box=57,2220,384,2483 size=700x563 on=G07
2026-12-02 08:40:08 UTC  CROP  P36 P36_c02.jpg scan_box=317,2282,651,2576 size=700x616 on=G07
2026-12-02 08:40:08 UTC  CROP  P24 P24_c03.jpg scan_box=1466,1570,1732,1667 size=700x255 on=G05
2026-12-02 08:40:08 UTC  CROP  P03 P03_c02.jpg scan_box=952,211,1339,348 size=700x248
2026-12-02 08:40:08 UTC  CROP  P28 P28_c02.jpg scan_box=1266,2205,1744,2273 size=700x100 on=G07
2026-12-02 08:41:17 UTC  READINGS  places=25 letters=49 seen_sha256=552bd625bebc5b1266a8c107f0cd647899745e430484676b685155412c8d8b2f
2026-12-02 08:43:01 UTC  CROP  P36 P36_c03.jpg scan_box=87,2239,631,2579 size=700x438 on=G07
2026-12-02 08:44:54 UTC  APPLY  places=25 changed=16 page_sha256=5342ab094d6a0b9427d5c1c17d02fc165a07a583384c73cd904e55b515efdab7 answers_sha256=48f749f442dba4a6b20e45ddd11fa7be2819d946076dd657d410ad08b1a11da4 unknown_commands=0
2026-12-02 08:44:54 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:45:23 UTC  CROP  X01 X01_c01.jpg scan_box=1576,2493,1716,2565 size=700x360 on=G07
2026-12-02 08:46:02 UTC  APPLY  places=25 changed=16 page_sha256=5342ab094d6a0b9427d5c1c17d02fc165a07a583384c73cd904e55b515efdab7 answers_sha256=48f749f442dba4a6b20e45ddd11fa7be2819d946076dd657d410ad08b1a11da4 unknown_commands=0
2026-12-02 08:46:02 UTC  DONE  all conditions hold
2026-12-02 09:13:17 UTC  APPLY  places=25 changed=16 page_sha256=5342ab094d6a0b9427d5c1c17d02fc165a07a583384c73cd904e55b515efdab7 answers_sha256=48f749f442dba4a6b20e45ddd11fa7be2819d946076dd657d410ad08b1a11da4 unknown_commands=0
2026-12-02 09:13:17 UTC  DONE  all conditions hold
2026-12-02 09:13:43 UTC  DONE  all conditions hold
```
