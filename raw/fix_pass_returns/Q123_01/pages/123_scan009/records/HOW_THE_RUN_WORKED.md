# How the run worked: Q123_01_123_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_01_123_009

Page: cote 123, scan 9. Written by tools/done.py from out/progress.log, 2026-12-03 12:12:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:06:37 UTC  PLACES  places=23 pictures=3 his=3 placed_by_map=28
2026-12-03 12:07:41 UTC  CROP  P01 P01_c01.jpg scan_box=194,266,414,346 size=700x255
2026-12-03 12:07:41 UTC  CROP  P03 P03_c01.jpg scan_box=188,344,355,436 size=700x386
2026-12-03 12:07:42 UTC  CROP  P04 P04_c01.jpg scan_box=111,442,452,537 size=700x195
2026-12-03 12:07:42 UTC  CROP  P06 P06_c01.jpg scan_box=1013,581,1201,658 size=700x287
2026-12-03 12:07:42 UTC  CROP  P07 P07_c01.jpg scan_box=196,685,556,772 size=700x169
2026-12-03 12:07:42 UTC  CROP  P07 P07_c02.jpg scan_box=705,643,1320,732 size=700x101
2026-12-03 12:07:42 UTC  CROP  P08 P08_c01.jpg scan_box=197,780,345,868 size=700x416
2026-12-03 12:07:42 UTC  CROP  P09 P09_c01.jpg scan_box=1150,714,1340,824 size=700x405
2026-12-03 12:07:42 UTC  CROP  P10 P10_c01.jpg scan_box=1342,741,1620,820 size=700x199
2026-12-03 12:07:43 UTC  CROP  P11 P11_c01.jpg scan_box=494,876,566,948 size=700x700
2026-12-03 12:07:43 UTC  CROP  P12 P12_c01.jpg scan_box=207,961,522,1071 size=700x244
2026-12-03 12:07:43 UTC  CROP  P13 P13_c01.jpg scan_box=634,925,960,1021 size=700x206
2026-12-03 12:07:43 UTC  CROP  P14 P14_c01.jpg scan_box=1183,923,1331,1004 size=700x383
2026-12-03 12:07:43 UTC  CROP  P15 P15_c01.jpg scan_box=228,1037,738,1151 size=700x156
2026-12-03 12:07:43 UTC  CROP  P16 P16_c01.jpg scan_box=242,1138,561,1223 size=700x187
2026-12-03 12:07:43 UTC  CROP  P17 P17_c01.jpg scan_box=238,1205,516,1283 size=700x196
2026-12-03 12:07:44 UTC  CROP  P19 P19_c01.jpg scan_box=1160,1276,1445,1365 size=700x219
2026-12-03 12:07:44 UTC  CROP  P21 P21_c01.jpg scan_box=243,1486,383,1594 size=700x540
2026-12-03 12:07:44 UTC  CROP  P22 P22_c01.jpg scan_box=571,1547,808,1648 size=700x298
2026-12-03 12:07:44 UTC  CROP  P23 P23_c01.jpg scan_box=711,1632,1097,1725 size=700x169
2026-12-03 12:07:44 UTC  CROP  P24 P24_c01.jpg scan_box=1411,1592,1558,1663 size=700x338
2026-12-03 12:07:44 UTC  CROP  P25 P25_c01.jpg scan_box=708,1685,1188,1777 size=700x134
2026-12-03 12:07:45 UTC  CROP  P28 P28_c01.jpg scan_box=314,1977,707,2082 size=700x187
2026-12-03 12:07:45 UTC  CROP  P28 P28_c02.jpg scan_box=718,1945,1153,2040 size=700x153
2026-12-03 12:07:45 UTC  CROP  P29 P29_c01.jpg scan_box=24,1842,313,1962 size=700x291 on=G03
2026-12-03 12:07:45 UTC  CROP  P29 P29_c02.jpg scan_box=24,1945,289,2072 size=700x335 on=G03
2026-12-03 12:09:38 UTC  READINGS  places=23 letters=46 seen_sha256=94a769bcc15f2f37251b84351148327feeabd16ed5e83c044f97df193024b930
2026-12-03 12:10:52 UTC  CROP  P07 P07_c03.jpg scan_box=799,640,927,738 size=700x536 on=G01
2026-12-03 12:10:52 UTC  CROP  X01 X01_c01.jpg scan_box=761,587,830,658 size=680x700 on=G01
2026-12-03 12:12:41 UTC  APPLY  places=23 changed=7 page_sha256=340581aa7026f284ee0efa5f32e54193e36e59b94aa2c316cbb61a9b20eb2791 answers_sha256=51b62e83e2fa4d74d888325301435d44cd4149da5c1e9d5093810aef7045f469 unknown_commands=0
2026-12-03 12:12:41 UTC  DONE  all conditions hold
```
