# How the run worked: Q85_02_85_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_02_85_009

Page: cote 85, scan 9. Written by tools/done.py from out/progress.log, 2026-12-03 08:33:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:28:05 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=22
2026-12-03 08:28:47 UTC  CROP  P01 P01_c01.jpg scan_box=1325,89,1472,148 size=700x281
2026-12-03 08:28:48 UTC  CROP  P01 P01_c02.jpg scan_box=1388,177,1528,245 size=700x340
2026-12-03 08:28:48 UTC  CROP  P02 P02_c01.jpg scan_box=996,357,1400,424 size=700x116
2026-12-03 08:28:48 UTC  CROP  P03 P03_c01.jpg scan_box=811,638,1076,725 size=700x230
2026-12-03 08:28:48 UTC  CROP  P04 P04_c01.jpg scan_box=824,797,1294,892 size=700x141
2026-12-03 08:28:48 UTC  CROP  P04 P04_c02.jpg scan_box=1045,799,1132,881 size=700x660
2026-12-03 08:28:48 UTC  CROP  P05 P05_c01.jpg scan_box=1179,1080,1298,1161 size=700x476
2026-12-03 08:28:48 UTC  CROP  P07 P07_c01.jpg scan_box=835,1430,994,1534 size=700x458
2026-12-03 08:28:49 UTC  CROP  P08 P08_c01.jpg scan_box=1186,1444,1499,1531 size=700x195
2026-12-03 08:28:49 UTC  CROP  P09 P09_c01.jpg scan_box=978,1519,1290,1609 size=700x202
2026-12-03 08:28:49 UTC  CROP  P15 P15_c01.jpg scan_box=1050,1818,1478,1902 size=700x137
2026-12-03 08:28:49 UTC  CROP  P16 P16_c01.jpg scan_box=326,1953,446,2001 size=700x280
2026-12-03 08:29:45 UTC  CROP  P05 P05_c02.jpg scan_box=1391,1150,1665,1249 size=700x253
2026-12-03 08:29:46 UTC  CROP  P17 P17_c01.jpg scan_box=466,2108,895,2203 size=700x155
2026-12-03 08:29:46 UTC  CROP  P18 P18_c01.jpg scan_box=682,2137,1140,2205 size=700x104
2026-12-03 08:29:46 UTC  CROP  P19 P19_c01.jpg scan_box=1202,2110,1484,2192 size=700x204
2026-12-03 08:29:46 UTC  CROP  P20 P20_c01.jpg scan_box=1547,2121,1642,2202 size=700x597
2026-12-03 08:29:46 UTC  CROP  P21 P21_c01.jpg scan_box=349,2172,871,2286 size=700x153
2026-12-03 08:29:46 UTC  CROP  P22 P22_c01.jpg scan_box=908,2243,1174,2344 size=700x266
2026-12-03 08:29:46 UTC  CROP  P22 P22_c02.jpg scan_box=1196,2254,1582,2340 size=700x156
2026-12-03 08:30:27 UTC  READINGS  places=16 letters=31 seen_sha256=11bcafc1deb276133f42e4ca44707190b9b1cd8cbfc6c0a064d47a2d9ef92d4b
2026-12-03 08:32:05 UTC  CROP  P03 P03_c02.jpg scan_box=287,552,760,670 size=700x175
2026-12-03 08:33:31 UTC  APPLY  places=16 changed=5 page_sha256=cd445c00761b2fadf708f9f409a03ccf416c2eb5b5fc2d981b71a66f5a30dd2f answers_sha256=210b83f43130be74dc723f5ad5b0b4fc460197e3ebf139f7122444b2ec3f21b2 unknown_commands=0
2026-12-03 08:33:31 UTC  DONE  all conditions hold
```
