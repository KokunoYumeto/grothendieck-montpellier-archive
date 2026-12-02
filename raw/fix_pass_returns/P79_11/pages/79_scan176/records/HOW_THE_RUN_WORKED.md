# How the run worked: P79_11_79_176

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_11_79_176

Page: cote 79, scan 176. Written by tools/done.py from out/progress.log, 2026-12-02 08:34:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:04:45 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=45
2026-12-02 08:07:18 UTC  CROP  P01 P01_c01.jpg scan_box=204,915,355,1008 size=700x431 on=M01
2026-12-02 08:07:18 UTC  CROP  P03 P03_c01.jpg scan_box=783,146,936,222 size=700x348
2026-12-02 08:07:18 UTC  CROP  P03 P03_c02.jpg scan_box=1000,140,1337,222 size=700x170
2026-12-02 08:07:18 UTC  CROP  P03 P03_c03.jpg scan_box=1321,139,1612,265 size=700x303
2026-12-02 08:07:19 UTC  CROP  P05 P05_c01.jpg scan_box=988,242,1257,332 size=700x234
2026-12-02 08:07:19 UTC  CROP  P12 P12_c01.jpg scan_box=1303,387,1419,452 size=700x392
2026-12-02 08:07:19 UTC  CROP  P13 P13_c01.jpg scan_box=1447,378,1610,440 size=700x266
2026-12-02 08:07:19 UTC  CROP  P18 P18_c01.jpg scan_box=1070,515,1483,635 size=700x203
2026-12-02 08:07:19 UTC  CROP  P29 P29_c01.jpg scan_box=1215,866,1599,987 size=700x221
2026-12-02 08:07:19 UTC  CROP  P30 P30_c01.jpg scan_box=790,1078,1088,1195 size=700x275
2026-12-02 08:07:19 UTC  CROP  P33 P33_c01.jpg scan_box=443,1227,547,1325 size=700x660
2026-12-02 08:07:20 UTC  CROP  P34 P34_c01.jpg scan_box=728,1235,1007,1346 size=700x278
2026-12-02 08:07:20 UTC  CROP  P34 P34_c02.jpg scan_box=1165,1169,1425,1285 size=700x312
2026-12-02 08:07:20 UTC  CROP  P35 P35_c01.jpg scan_box=816,1324,1119,1473 size=700x344 on=G03
2026-12-02 08:07:20 UTC  CROP  P36 P36_c01.jpg scan_box=803,1629,1041,1739 size=700x324
2026-12-02 08:07:20 UTC  CROP  P36 P36_c02.jpg scan_box=892,1509,1252,1656 size=700x286
2026-12-02 08:07:20 UTC  CROP  P37 P37_c01.jpg scan_box=1283,1693,1438,1773 size=700x361
2026-12-02 08:07:21 UTC  CROP  P38 P38_c01.jpg scan_box=1003,1796,1271,1903 size=700x279
2026-12-02 08:07:21 UTC  CROP  P39 P39_c01.jpg scan_box=762,1888,885,1986 size=700x558
2026-12-02 08:07:21 UTC  CROP  P40 P40_c01.jpg scan_box=1030,1879,1523,1976 size=700x138
2026-12-02 08:07:21 UTC  CROP  P41 P41_c01.jpg scan_box=959,1953,1584,2048 size=700x106
2026-12-02 08:07:21 UTC  CROP  P43 P43_c01.jpg scan_box=708,2154,1296,2275 size=700x144
2026-12-02 08:07:21 UTC  CROP  P44 P44_c01.jpg scan_box=467,2243,1090,2325 size=700x92
2026-12-02 08:07:21 UTC  CROP  P45 P45_c01.jpg scan_box=1356,2162,1659,2259 size=700x224
2026-12-02 08:07:22 UTC  CROP  P46 P46_c01.jpg scan_box=43,663,427,927 size=700x481 on=page.jpg
2026-12-02 08:09:03 UTC  CROP  P03 P03_c04.jpg scan_box=1332,168,1407,220 size=700x485
2026-12-02 08:09:03 UTC  CROP  P03 P03_c05.jpg scan_box=1525,151,1618,219 size=700x512
2026-12-02 08:10:05 UTC  READINGS  places=21 letters=42 seen_sha256=fcb078cdaf71c6309cd16563286b1b864a512d6af866bb483ef06d2ee1848743
2026-12-02 08:14:41 UTC  APPLY  places=21 changed=8 page_sha256=435617d3dc0682ddfedc9e5ebc77786e023f064d1d15c7068fe5dba23117813c answers_sha256=ec36127545c6d1aca9bb326a7e54434db26eeca3f3edc6e849d35353a04b7ec8 unknown_commands=0
2026-12-02 08:14:41 UTC  DONE  all conditions hold
2026-12-02 08:33:08 UTC  DONE  all conditions hold
2026-12-02 08:34:59 UTC  DONE  all conditions hold
```
