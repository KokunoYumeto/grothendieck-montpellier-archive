# How the run worked: Q156x9_21_156-9_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_21_156-9_106

Page: cote 156-9, scan 106. Written by tools/done.py from out/progress.log, 2026-12-03 12:25:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 16 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 25 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:12:26 UTC  PLACES  places=32 pictures=4 his=0 placed_by_map=35
2026-12-03 12:14:06 UTC  CROP  P01 P01_c01.jpg scan_box=238,73,325,142 size=700x555
2026-12-03 12:14:06 UTC  CROP  P02 P02_c01.jpg scan_box=372,65,454,140 size=700x640
2026-12-03 12:14:06 UTC  CROP  P03 P03_c01.jpg scan_box=943,54,1082,173 size=700x599
2026-12-03 12:14:06 UTC  CROP  P04 P04_c01.jpg scan_box=373,145,456,229 size=692x700
2026-12-03 12:14:06 UTC  CROP  P05 P05_c01.jpg scan_box=906,151,999,227 size=700x572
2026-12-03 12:14:06 UTC  CROP  P06 P06_c01.jpg scan_box=1116,176,1418,284 size=700x250
2026-12-03 12:14:07 UTC  CROP  P07 P07_c01.jpg scan_box=1241,241,1313,325 size=600x700
2026-12-03 12:14:07 UTC  CROP  P08 P08_c01.jpg scan_box=339,333,683,444 size=700x226
2026-12-03 12:14:07 UTC  CROP  P09 P09_c01.jpg scan_box=806,323,1151,457 size=700x272
2026-12-03 12:14:07 UTC  CROP  P09 P09_c02.jpg scan_box=1158,322,1384,412 size=700x279
2026-12-03 12:14:07 UTC  CROP  P10 P10_c01.jpg scan_box=370,627,694,714 size=700x188
2026-12-03 12:14:07 UTC  CROP  P11 P11_c01.jpg scan_box=374,703,703,812 size=700x232
2026-12-03 12:14:07 UTC  CROP  P11 P11_c02.jpg scan_box=714,688,1055,797 size=700x224
2026-12-03 12:14:08 UTC  CROP  P12 P12_c01.jpg scan_box=422,809,511,903 size=663x700
2026-12-03 12:14:08 UTC  CROP  P13 P13_c01.jpg scan_box=1034,778,1286,858 size=700x222
2026-12-03 12:14:08 UTC  CROP  P15 P15_c01.jpg scan_box=402,1232,487,1326 size=633x700
2026-12-03 12:14:08 UTC  CROP  P16 P16_c01.jpg scan_box=903,1209,980,1298 size=606x700
2026-12-03 12:14:08 UTC  CROP  P17 P17_c01.jpg scan_box=1006,1190,1290,1308 size=700x291
2026-12-03 12:14:08 UTC  CROP  P18 P18_c01.jpg scan_box=1588,1177,1670,1287 size=522x700
2026-12-03 12:14:08 UTC  CROP  P19 P19_c01.jpg scan_box=465,1310,652,1412 size=700x382
2026-12-03 12:14:09 UTC  CROP  P19 P19_c02.jpg scan_box=853,1275,1225,1367 size=700x173
2026-12-03 12:14:09 UTC  CROP  P20 P20_c01.jpg scan_box=398,1463,487,1555 size=677x700
2026-12-03 12:14:09 UTC  CROP  P21 P21_c01.jpg scan_box=1262,1419,1536,1502 size=700x212
2026-12-03 12:14:09 UTC  CROP  P22 P22_c01.jpg scan_box=298,1620,932,1752 size=700x146
2026-12-03 12:14:09 UTC  CROP  P23 P23_c01.jpg scan_box=554,1759,865,1849 size=700x203
2026-12-03 12:14:09 UTC  CROP  P24 P24_c01.jpg scan_box=292,1858,465,1951 size=700x376
2026-12-03 12:14:10 UTC  CROP  P26 P26_c01.jpg scan_box=1413,1765,1523,1897 size=583x700
2026-12-03 12:14:10 UTC  CROP  P28 P28_c01.jpg scan_box=422,2182,526,2247 size=700x438
2026-12-03 12:14:10 UTC  CROP  P29 P29_c01.jpg scan_box=870,2065,1406,2210 size=700x189
2026-12-03 12:14:10 UTC  CROP  P30 P30_c01.jpg scan_box=1058,2114,1630,2210 size=700x117
2026-12-03 12:14:10 UTC  CROP  P31 P31_c01.jpg scan_box=422,2233,525,2293 size=700x408
2026-12-03 12:14:10 UTC  CROP  P32 P32_c01.jpg scan_box=947,2190,1163,2275 size=700x275
2026-12-03 12:14:11 UTC  CROP  P33 P33_c01.jpg scan_box=1103,2236,1467,2317 size=700x156
2026-12-03 12:14:11 UTC  CROP  P34 P34_c01.jpg scan_box=577,2284,1233,2346 size=700x66
2026-12-03 12:14:11 UTC  CROP  P35 P35_c01.jpg scan_box=1253,2265,1564,2350 size=700x191
2026-12-03 12:14:11 UTC  CROP  X01 X01_c01.jpg scan_box=1080,1790,1404,1874 size=700x181 on=G04
2026-12-03 12:16:34 UTC  READINGS  places=32 letters=54 seen_sha256=e9d5e0bc2e0ae76e7751c72adf9825a98332fcc0703af7f73fe06d0afd4e301d
2026-12-03 12:18:46 UTC  CROP  X02 X02_c01.jpg scan_box=1023,1504,1305,1589 size=700x211 on=G03
2026-12-03 12:18:46 UTC  CROP  X03 X03_c01.jpg scan_box=1109,186,1423,326 size=700x312 on=G01
2026-12-03 12:22:11 UTC  APPLY  places=32 changed=22 page_sha256=4b1ca0212cf9de37f9cafa23f2168a275a7a041a029167ef54efd0716545dd1d answers_sha256=e57785dc2bfb1fc54559767b03b928139c80f8fa0e977fa9a10dd4444dcb4476 unknown_commands=0
2026-12-03 12:22:11 UTC  DONE  all conditions hold
2026-12-03 12:25:33 UTC  DONE  all conditions hold
```
