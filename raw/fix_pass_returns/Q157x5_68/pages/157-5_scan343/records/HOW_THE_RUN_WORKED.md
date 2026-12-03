# How the run worked: Q157x5_68_157-5_343

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_68_157-5_343

Page: cote 157-5, scan 343. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:17 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=18
2026-12-03 15:46:37 UTC  CROP  P01 P01_c01.jpg scan_box=459,263,693,369 size=700x317
2026-12-03 15:46:38 UTC  CROP  P02 P02_c01.jpg scan_box=453,549,722,724 size=700x455
2026-12-03 15:46:38 UTC  CROP  P05 P05_c01.jpg scan_box=1202,945,1652,1061 size=700x180
2026-12-03 15:46:38 UTC  CROP  P06 P06_c01.jpg scan_box=828,1133,1149,1255 size=700x266
2026-12-03 15:46:38 UTC  CROP  P07 P07_c01.jpg scan_box=242,1366,416,1443 size=700x310
2026-12-03 15:46:38 UTC  CROP  P08 P08_c01.jpg scan_box=1194,1195,1607,1320 size=700x212
2026-12-03 15:46:39 UTC  CROP  P09 P09_c01.jpg scan_box=931,1545,1066,1633 size=700x456
2026-12-03 15:46:39 UTC  CROP  P13 P13_c01.jpg scan_box=1185,1816,1371,1930 size=700x429
2026-12-03 15:46:39 UTC  CROP  P14 P14_c01.jpg scan_box=764,1934,1021,2067 size=700x362
2026-12-03 15:46:40 UTC  CROP  P15 P15_c01.jpg scan_box=1535,1922,1665,2035 size=700x608
2026-12-03 15:46:40 UTC  CROP  P16 P16_c01.jpg scan_box=617,2089,747,2176 size=700x468
2026-12-03 15:46:40 UTC  CROP  P18 P18_c01.jpg scan_box=819,2136,1144,2290 size=700x332
2026-12-03 15:46:40 UTC  CROP  P18 P18_c02.jpg scan_box=856,2239,1268,2347 size=700x183
2026-12-03 15:46:41 UTC  CROP  P10 P10_c01.jpg scan_box=408,1720,589,1823 size=700x398
2026-12-03 15:46:41 UTC  CROP  P17 P17_c01.jpg scan_box=1045,2002,1263,2109 size=700x344
2026-12-03 15:48:21 UTC  CROP  P01 P01_c02.jpg scan_box=223,432,445,522 size=700x284
2026-12-03 15:48:22 UTC  CROP  P08 P08_c02.jpg scan_box=928,1233,1183,1359 size=700x346
2026-12-03 15:48:22 UTC  CROP  P14 P14_c02.jpg scan_box=1113,1909,1507,2034 size=700x222
2026-12-03 15:48:22 UTC  CROP  P18 P18_c03.jpg scan_box=493,2140,852,2347 size=700x404
2026-12-03 15:49:31 UTC  READINGS  places=12 letters=12 seen_sha256=0da9fc25db827d1db6311e501765d4abb901f8eae4c262cedb1b619aa2f61f85
2026-12-03 15:50:03 UTC  CROP  P03 P03_c01.jpg scan_box=1347,696,1436,747 size=700x401
2026-12-03 15:52:50 UTC  APPLY  places=12 changed=11 page_sha256=91364cf714734f700601b15c93caafe7bd44720b2c4b78dd104897b8870b122b answers_sha256=394e262753775f9bea3a184bfbd0e252e2ffd131ffa5f674bf89bd2656d701f3 unknown_commands=0
2026-12-03 15:52:51 UTC  DONE  all conditions hold
2026-12-03 15:57:53 UTC  DONE  all conditions hold
```
