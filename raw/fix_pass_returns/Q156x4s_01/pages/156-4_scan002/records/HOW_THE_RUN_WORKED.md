# How the run worked: Q156x4s_01_156-4_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_01_156-4_002

Page: cote 156-4, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 15:43:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 4 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:36:31 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=28
2026-12-02 15:38:09 UTC  CROP  P02 P02_c01.jpg scan_box=360,554,682,686 size=700x287
2026-12-02 15:38:09 UTC  CROP  P03 P03_c01.jpg scan_box=1109,699,1510,812 size=700x197
2026-12-02 15:38:10 UTC  CROP  P06 P06_c01.jpg scan_box=1068,918,1270,1034 size=700x402
2026-12-02 15:38:10 UTC  CROP  P07 P07_c01.jpg scan_box=1124,1033,1325,1142 size=700x380
2026-12-02 15:38:10 UTC  CROP  P08 P08_c01.jpg scan_box=987,1253,1320,1337 size=700x177
2026-12-02 15:38:10 UTC  CROP  P09 P09_c01.jpg scan_box=1304,1337,1568,1450 size=700x300
2026-12-02 15:38:10 UTC  CROP  P12 P12_c01.jpg scan_box=1153,1610,1375,1735 size=700x394
2026-12-02 15:38:10 UTC  CROP  P13 P13_c01.jpg scan_box=1393,1619,1486,1711 size=700x692
2026-12-02 15:38:11 UTC  CROP  P14 P14_c01.jpg scan_box=550,1737,969,1833 size=700x160
2026-12-02 15:38:38 UTC  CROP  P03 P03_c02.jpg scan_box=224,816,592,914 size=700x186
2026-12-02 15:38:38 UTC  CROP  P16 P16_c01.jpg scan_box=649,1979,1305,2054 size=700x80 on=G04
2026-12-02 15:38:38 UTC  CROP  P17 P17_c01.jpg scan_box=1114,2062,1354,2117 size=700x160 on=G04
2026-12-02 15:38:38 UTC  CROP  P18 P18_c01.jpg scan_box=1318,2049,1677,2122 size=700x142
2026-12-02 15:38:38 UTC  CROP  P20 P20_c01.jpg scan_box=822,2118,1403,2184 size=700x80
2026-12-02 15:38:39 UTC  CROP  P21 P21_c01.jpg scan_box=627,2149,1078,2232 size=700x129
2026-12-02 15:38:39 UTC  CROP  P26 P26_c01.jpg scan_box=873,2253,1303,2357 size=700x169
2026-12-02 15:38:39 UTC  CROP  P27 P27_c01.jpg scan_box=1347,2260,1517,2335 size=700x309
2026-12-02 15:38:39 UTC  CROP  P29 P29_c01.jpg scan_box=1355,35,1662,255 size=700x502 on=page.jpg
2026-12-02 15:38:39 UTC  CROP  P30 P30_c01.jpg scan_box=3,1485,299,1936 size=459x700 on=page.jpg
2026-12-02 15:39:54 UTC  READINGS  places=17 letters=19 seen_sha256=115150e03d03f8e97ce9ddc9e7daae49901f1b791389ff8e7c5a6f10f243cd79
2026-12-02 15:41:44 UTC  CROP  X01 X01_c01.jpg scan_box=901,1631,1001,1712 size=700x567 on=G03
2026-12-02 15:43:31 UTC  APPLY  places=17 changed=9 page_sha256=edda3b48cff9a6aa4cb6549594ebe27804045181b5bd06bc5b019e675884a23f answers_sha256=dfd3c39ed2cd232e3380f81bcee6780dc88805e16a678f177918646d36aa1273 unknown_commands=0
2026-12-02 15:43:31 UTC  DONE  all conditions hold
```
