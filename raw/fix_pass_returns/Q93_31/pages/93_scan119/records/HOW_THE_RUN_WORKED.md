# How the run worked: Q93_31_93_119

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_31_93_119

Page: cote 93, scan 119. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 21 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 18 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:48:56 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=42
2026-12-02 08:50:04 UTC  CROP  P02 P02_c01.jpg scan_box=919,40,1202,97 size=700x141
2026-12-02 08:50:05 UTC  CROP  P04 P04_c01.jpg scan_box=254,200,447,275 size=700x272
2026-12-02 08:50:05 UTC  CROP  P05 P05_c01.jpg scan_box=1313,159,1407,220 size=700x454
2026-12-02 08:50:05 UTC  CROP  P13 P13_c01.jpg scan_box=765,498,1081,581 size=700x184
2026-12-02 08:50:05 UTC  CROP  P14 P14_c01.jpg scan_box=1104,497,1347,573 size=700x219
2026-12-02 08:50:05 UTC  CROP  P15 P15_c01.jpg scan_box=559,666,879,765 size=700x217
2026-12-02 08:50:05 UTC  CROP  P15 P15_c02.jpg scan_box=1338,696,1512,763 size=700x270
2026-12-02 08:50:05 UTC  CROP  P16 P16_c01.jpg scan_box=886,750,1169,836 size=700x213
2026-12-02 08:50:06 UTC  CROP  P18 P18_c01.jpg scan_box=236,754,334,832 size=700x557
2026-12-02 08:50:06 UTC  CROP  P19 P19_c01.jpg scan_box=480,1046,746,1148 size=700x268
2026-12-02 08:50:06 UTC  CROP  P20 P20_c01.jpg scan_box=871,1002,1188,1116 size=700x252
2026-12-02 08:50:06 UTC  CROP  P21 P21_c01.jpg scan_box=639,1120,794,1207 size=700x393
2026-12-02 08:50:06 UTC  CROP  P22 P22_c01.jpg scan_box=692,1176,957,1263 size=700x230
2026-12-02 08:50:06 UTC  CROP  P23 P23_c01.jpg scan_box=253,1247,559,1362 size=700x263
2026-12-02 08:50:07 UTC  CROP  P24 P24_c01.jpg scan_box=545,1352,732,1443 size=700x341
2026-12-02 08:50:07 UTC  CROP  P24 P24_c02.jpg scan_box=553,1422,701,1491 size=700x326
2026-12-02 08:50:07 UTC  CROP  P25 P25_c01.jpg scan_box=1150,1333,1384,1417 size=700x251
2026-12-02 08:50:07 UTC  CROP  P26 P26_c01.jpg scan_box=570,1477,718,1542 size=700x307
2026-12-02 08:50:07 UTC  CROP  P29 P29_c01.jpg scan_box=224,1623,576,1707 size=700x167
2026-12-02 08:50:07 UTC  CROP  P30 P30_c01.jpg scan_box=698,1653,930,1753 size=700x302
2026-12-02 08:50:07 UTC  CROP  P31 P31_c01.jpg scan_box=265,1775,527,1868 size=700x248
2026-12-02 08:50:08 UTC  CROP  P33 P33_c01.jpg scan_box=263,1864,434,1945 size=700x332
2026-12-02 08:50:08 UTC  CROP  P34 P34_c01.jpg scan_box=509,1858,889,1937 size=700x146
2026-12-02 08:50:08 UTC  CROP  P38 P38_c01.jpg scan_box=1295,1980,1446,2077 size=700x450
2026-12-02 08:50:08 UTC  CROP  P39 P39_c01.jpg scan_box=254,2083,552,2165 size=700x193
2026-12-02 08:50:08 UTC  CROP  P41 P41_c01.jpg scan_box=972,2066,1425,2139 size=700x113
2026-12-02 08:50:08 UTC  CROP  P43 P43_c01.jpg scan_box=33,1048,292,1664 size=294x700 on=G03
2026-12-02 08:50:09 UTC  CROP  P43 P43_c02.jpg scan_box=39,1371,260,1635 size=586x700 on=G03
2026-12-02 08:52:02 UTC  READINGS  places=28 letters=56 seen_sha256=4ee6d90a6bb2e6552911908dd6daf82b966bf2b06af81857c53a7bb2eb13bc13
2026-12-02 08:53:24 UTC  CROP  X01 X01_c01.jpg scan_box=570,1477,718,1542 size=700x307 on=G03
2026-12-02 08:53:25 UTC  CROP  X02 X02_c01.jpg scan_box=480,114,786,210 size=700x220 on=G01
2026-12-02 08:53:25 UTC  CROP  P29 P29_c02.jpg scan_box=224,1615,748,1708 size=700x124
2026-12-02 08:53:25 UTC  CROP  P27 P27_c01.jpg scan_box=684,1465,921,1535 size=700x207
2026-12-02 08:55:17 UTC  APPLY  places=28 changed=9 page_sha256=93ca6732e2ad77c79884eeeb0117cbc3d2e3d8561696f855d1453d7f53d466e1 answers_sha256=d52272e804daa3f9b8c429f574c9e38aba53de7756738ffe42d580bdf850219c unknown_commands=0
2026-12-02 08:55:17 UTC  DONE  all conditions hold
2026-12-02 09:33:31 UTC  DONE  all conditions hold
```
