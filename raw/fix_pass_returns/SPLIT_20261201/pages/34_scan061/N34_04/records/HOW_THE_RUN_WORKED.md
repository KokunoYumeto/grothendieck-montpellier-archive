# How the run worked: N34_04_34_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_04_34_061

Page: cote 34, scan 61. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:00:43 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=18
2026-12-01 18:01:27 UTC  CROP  P01 P01_c01.jpg scan_box=546,44,740,128 size=700x303
2026-12-01 18:01:27 UTC  CROP  P01 P01_c02.jpg scan_box=969,38,1143,131 size=700x374
2026-12-01 18:01:27 UTC  CROP  P01 P01_c03.jpg scan_box=559,164,728,246 size=700x340
2026-12-01 18:01:27 UTC  CROP  P03 P03_c01.jpg scan_box=951,338,1058,428 size=700x589
2026-12-01 18:01:28 UTC  CROP  P10 P10_c01.jpg scan_box=933,704,1482,788 size=700x107
2026-12-01 18:01:28 UTC  CROP  P17 P17_c01.jpg scan_box=1155,915,1428,1002 size=700x223
2026-12-01 18:01:28 UTC  CROP  P21 P21_c01.jpg scan_box=261,1151,566,1237 size=700x197
2026-12-01 18:01:29 UTC  CROP  P22 P22_c01.jpg scan_box=536,1108,707,1193 size=700x348
2026-12-01 18:01:29 UTC  CROP  P23 P23_c01.jpg scan_box=745,1131,1011,1209 size=700x205
2026-12-01 18:01:29 UTC  CROP  P25 P25_c01.jpg scan_box=951,1211,1091,1291 size=700x400
2026-12-01 18:01:29 UTC  CROP  P27 P27_c01.jpg scan_box=1173,1353,1245,1438 size=593x700
2026-12-01 18:01:30 UTC  CROP  P31 P31_c01.jpg scan_box=238,1711,641,1801 size=700x156
2026-12-01 18:01:30 UTC  CROP  P34 P34_c01.jpg scan_box=498,1849,1196,1959 size=700x110
2026-12-01 18:01:31 UTC  CROP  P36 P36_c01.jpg scan_box=544,1963,702,2039 size=700x337
2026-12-01 18:01:31 UTC  CROP  P38 P38_c01.jpg scan_box=1193,1996,1363,2084 size=700x362
2026-12-01 18:02:22 UTC  READINGS  places=13 letters=26 seen_sha256=25d72abffa5a85945d8195a5a69bef5db3e4baf6d31c98395905bdacd8d508fd
2026-12-01 18:03:01 UTC  CROP  P31 P31_c02.jpg scan_box=332,1717,620,1791 size=700x180
2026-12-01 18:03:01 UTC  CROP  P10 P10_c02.jpg scan_box=1050,718,1188,778 size=700x304
2026-12-01 18:04:17 UTC  APPLY  places=13 changed=2 page_sha256=f49308f52bba2b53550f4ee73446df5cf91557b85ad1460671c8cff6b6fa196c answers_sha256=9f83a4564865ce1802bc0837b27b0a120d99033bf985e183df099400feac9457 unknown_commands=0
2026-12-01 18:04:17 UTC  DONE  all conditions hold
2026-12-01 18:05:41 UTC  DONE  all conditions hold
```
