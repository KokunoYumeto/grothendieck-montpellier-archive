# How the run worked: Q21_01_21_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_01_21_005

Page: cote 21, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 08:57:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:28:21 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=64
2026-12-02 08:29:11 UTC  CROP  P02 P02_c01.jpg scan_box=1327,173,1428,227 size=700x374
2026-12-02 08:29:11 UTC  CROP  P03 P03_c01.jpg scan_box=1527,176,1622,224 size=700x354
2026-12-02 08:29:12 UTC  CROP  P07 P07_c01.jpg scan_box=230,329,481,386 size=700x159
2026-12-02 08:29:12 UTC  CROP  P13 P13_c01.jpg scan_box=675,600,717,648 size=612x700
2026-12-02 08:29:12 UTC  CROP  P17 P17_c01.jpg scan_box=1292,614,1425,670 size=700x295
2026-12-02 08:29:12 UTC  CROP  P20 P20_c01.jpg scan_box=883,716,985,758 size=700x288
2026-12-02 08:29:12 UTC  CROP  P24 P24_c01.jpg scan_box=693,817,789,861 size=700x321
2026-12-02 08:29:12 UTC  CROP  P25 P25_c01.jpg scan_box=911,817,1085,875 size=700x233
2026-12-02 08:29:13 UTC  CROP  P29 P29_c01.jpg scan_box=673,913,711,971 size=459x700
2026-12-02 08:29:13 UTC  CROP  P30 P30_c01.jpg scan_box=532,968,691,1021 size=700x233
2026-12-02 08:29:13 UTC  CROP  P33 P33_c01.jpg scan_box=218,1017,851,1074 size=700x63
2026-12-02 08:29:13 UTC  CROP  P37 P37_c01.jpg scan_box=374,1127,456,1180 size=700x452
2026-12-02 08:29:13 UTC  CROP  P39 P39_c01.jpg scan_box=1281,1199,1448,1255 size=700x235
2026-12-02 08:29:13 UTC  CROP  P41 P41_c01.jpg scan_box=857,1296,1172,1347 size=700x113
2026-12-02 08:29:13 UTC  CROP  P43 P43_c01.jpg scan_box=212,1408,459,1466 size=700x164
2026-12-02 08:29:14 UTC  CROP  P44 P44_c01.jpg scan_box=1387,1401,1657,1482 size=700x210
2026-12-02 08:29:14 UTC  CROP  P52 P52_c01.jpg scan_box=1240,1643,1451,1703 size=700x199
2026-12-02 08:29:14 UTC  CROP  P54 P54_c01.jpg scan_box=204,1777,340,1833 size=700x288
2026-12-02 08:29:14 UTC  CROP  P57 P57_c01.jpg scan_box=1307,1905,1453,1957 size=700x249
2026-12-02 08:29:14 UTC  CROP  P58 P58_c01.jpg scan_box=727,1944,894,2003 size=700x247
2026-12-02 08:29:14 UTC  CROP  P61 P61_c01.jpg scan_box=1024,2043,1156,2112 size=700x366
2026-12-02 08:29:14 UTC  CROP  P64 P64_c01.jpg scan_box=1448,2101,1551,2170 size=700x469
2026-12-02 08:30:32 UTC  READINGS  places=23 letters=46 seen_sha256=eed542814bf095d17ffddfbcf4ff1cb009067b8284b54817d9a7e69b5305e513
2026-12-02 08:32:26 UTC  CROP  X01 X01_c01.jpg scan_box=1114,1085,1248,1139 size=700x282 on=G04
2026-12-02 08:32:26 UTC  CROP  X02 X02_c01.jpg scan_box=1173,1784,1327,1844 size=700x273 on=G06
2026-12-02 08:32:27 UTC  CROP  X03 X03_c01.jpg scan_box=944,1086,1050,1136 size=700x330 on=G04
2026-12-02 08:33:56 UTC  APPLY  places=23 changed=10 page_sha256=3ee597f9b03a1fb557cc337eae2d7df085e3aedeae9d3f4edd10a1aedd147821 answers_sha256=25cac58cf357c5712be01a0f0f1a8ff2dbe3cc8abf325d68e5f39c890022f10b unknown_commands=0
2026-12-02 08:33:56 UTC  DONE  all conditions hold
2026-12-02 08:57:15 UTC  DONE  all conditions hold
```
