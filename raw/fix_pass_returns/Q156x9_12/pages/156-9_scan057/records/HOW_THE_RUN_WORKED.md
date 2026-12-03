# How the run worked: Q156x9_12_156-9_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_12_156-9_057

Page: cote 156-9, scan 57. Written by tools/done.py from out/progress.log, 2026-12-03 14:13:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 15 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:06:05 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=26
2026-12-03 14:07:42 UTC  CROP  P01 P01_c01.jpg scan_box=254,241,344,342 size=624x700
2026-12-03 14:07:42 UTC  CROP  P02 P02_c01.jpg scan_box=1491,250,1598,306 size=700x366
2026-12-03 14:07:42 UTC  CROP  P03 P03_c01.jpg scan_box=1487,186,1664,332 size=700x577
2026-12-03 14:07:42 UTC  CROP  P04 P04_c01.jpg scan_box=1166,334,1376,429 size=700x317
2026-12-03 14:07:42 UTC  CROP  P05 P05_c01.jpg scan_box=342,504,407,570 size=689x700
2026-12-03 14:07:43 UTC  CROP  P06 P06_c01.jpg scan_box=337,581,414,647 size=700x600
2026-12-03 14:07:43 UTC  CROP  P07 P07_c01.jpg scan_box=930,522,1042,646 size=632x700
2026-12-03 14:07:43 UTC  CROP  P08 P08_c01.jpg scan_box=1483,560,1603,625 size=700x379
2026-12-03 14:07:43 UTC  CROP  P10 P10_c01.jpg scan_box=909,750,1224,873 size=700x273
2026-12-03 14:07:43 UTC  CROP  P11 P11_c01.jpg scan_box=249,1025,530,1110 size=700x212
2026-12-03 14:07:43 UTC  CROP  P12 P12_c01.jpg scan_box=945,990,1389,1124 size=700x211
2026-12-03 14:07:44 UTC  CROP  P13 P13_c01.jpg scan_box=243,1231,521,1316 size=700x214
2026-12-03 14:07:44 UTC  CROP  P14 P14_c01.jpg scan_box=571,1179,741,1295 size=700x478
2026-12-03 14:07:44 UTC  CROP  P15 P15_c01.jpg scan_box=1006,1174,1296,1280 size=700x256
2026-12-03 14:07:44 UTC  CROP  P17 P17_c01.jpg scan_box=1282,1249,1651,1382 size=700x252
2026-12-03 14:07:44 UTC  CROP  P18 P18_c01.jpg scan_box=1038,1375,1113,1462 size=603x700
2026-12-03 14:07:45 UTC  CROP  P19 P19_c01.jpg scan_box=811,1489,1062,1581 size=700x257
2026-12-03 14:07:45 UTC  CROP  P20 P20_c01.jpg scan_box=645,1572,1246,1666 size=700x109
2026-12-03 14:07:45 UTC  CROP  P22 P22_c01.jpg scan_box=742,1925,835,2028 size=632x700
2026-12-03 14:07:45 UTC  CROP  P23 P23_c01.jpg scan_box=1402,1924,1559,2011 size=700x388
2026-12-03 14:07:45 UTC  CROP  P24 P24_c01.jpg scan_box=941,2025,1162,2119 size=700x298
2026-12-03 14:07:46 UTC  CROP  P25 P25_c01.jpg scan_box=589,2124,781,2196 size=700x262
2026-12-03 14:07:46 UTC  CROP  P26 P26_c01.jpg scan_box=944,2107,1080,2178 size=700x365
2026-12-03 14:07:46 UTC  CROP  P27 P27_c01.jpg scan_box=543,2166,767,2256 size=700x281
2026-12-03 14:09:16 UTC  READINGS  places=24 letters=44 seen_sha256=2d1dc6fcd1d62188556f2a11f3ed1b7e235a4b534e5c15eadfd8688d3c4ba1ba
2026-12-03 14:11:07 UTC  CROP  P15 P15_c02.jpg scan_box=1234,1111,1452,1222 size=700x356
2026-12-03 14:11:07 UTC  CROP  P17 P17_c02.jpg scan_box=1361,1247,1650,1323 size=700x184
2026-12-03 14:13:47 UTC  APPLY  places=24 changed=17 page_sha256=8a51ddbf207e8c45155c558d41d2f87926b73d2f32a9c453103550ef24903892 answers_sha256=a4585636429d08c92c4268ae3493788a454fbf37a1d97b1bc3870054b942cf91 unknown_commands=0
2026-12-03 14:13:47 UTC  DONE  all conditions hold
```
