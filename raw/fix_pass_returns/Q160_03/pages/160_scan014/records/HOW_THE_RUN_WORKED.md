# How the run worked: Q160_03_160_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_03_160_014

Page: cote 160, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 09:17:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 4 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 21 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 16 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:54:51 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=38
2026-12-02 08:56:20 UTC  CROP  P03 P03_c01.jpg scan_box=318,145,577,217 size=700x195
2026-12-02 08:56:20 UTC  CROP  P05 P05_c01.jpg scan_box=1003,147,1528,241 size=700x125
2026-12-02 08:56:20 UTC  CROP  P08 P08_c01.jpg scan_box=1151,245,1518,340 size=700x181
2026-12-02 08:56:20 UTC  CROP  P08 P08_c02.jpg scan_box=342,336,682,431 size=700x196
2026-12-02 08:56:20 UTC  CROP  P09 P09_c01.jpg scan_box=1421,343,1658,435 size=700x272
2026-12-02 08:56:21 UTC  CROP  P13 P13_c01.jpg scan_box=1181,519,1387,670 size=700x513
2026-12-02 08:56:21 UTC  CROP  P14 P14_c01.jpg scan_box=474,632,605,734 size=700x545
2026-12-02 08:56:21 UTC  CROP  P16 P16_c01.jpg scan_box=436,765,710,839 size=700x189
2026-12-02 08:56:21 UTC  CROP  P17 P17_c01.jpg scan_box=1387,745,1613,833 size=700x273
2026-12-02 08:56:21 UTC  CROP  P18 P18_c01.jpg scan_box=511,829,891,930 size=700x186
2026-12-02 08:56:21 UTC  CROP  P19 P19_c01.jpg scan_box=1094,848,1184,898 size=700x389
2026-12-02 08:56:22 UTC  CROP  P20 P20_c01.jpg scan_box=506,934,819,1046 size=700x250
2026-12-02 08:56:22 UTC  CROP  P21 P21_c01.jpg scan_box=784,1070,953,1119 size=700x203
2026-12-02 08:56:22 UTC  CROP  P22 P22_c01.jpg scan_box=461,1173,518,1240 size=596x700
2026-12-02 08:56:22 UTC  CROP  P23 P23_c01.jpg scan_box=988,1162,1166,1258 size=700x378
2026-12-02 08:56:22 UTC  CROP  P24 P24_c01.jpg scan_box=1366,1173,1604,1246 size=700x215
2026-12-02 08:56:22 UTC  CROP  P26 P26_c01.jpg scan_box=1314,1273,1460,1339 size=700x316
2026-12-02 08:56:22 UTC  CROP  P27 P27_c01.jpg scan_box=746,1440,1021,1537 size=700x247
2026-12-02 08:56:23 UTC  CROP  P29 P29_c01.jpg scan_box=1286,1561,1523,1633 size=700x213
2026-12-02 08:56:23 UTC  CROP  P30 P30_c01.jpg scan_box=716,1675,817,1758 size=700x575
2026-12-02 08:56:23 UTC  CROP  P30 P30_c02.jpg scan_box=1069,1629,1231,1733 size=700x449
2026-12-02 08:56:23 UTC  CROP  P31 P31_c01.jpg scan_box=1120,1795,1386,1870 size=700x197
2026-12-02 08:56:23 UTC  CROP  P32 P32_c01.jpg scan_box=1207,1902,1267,1975 size=575x700
2026-12-02 08:56:23 UTC  CROP  P34 P34_c01.jpg scan_box=1003,2012,1185,2119 size=700x412
2026-12-02 08:56:23 UTC  CROP  P35 P35_c01.jpg scan_box=1317,1996,1426,2098 size=700x655
2026-12-02 08:56:24 UTC  CROP  P38 P38_c01.jpg scan_box=376,2190,635,2291 size=700x273
2026-12-02 08:58:06 UTC  READINGS  places=27 letters=54 seen_sha256=6db7a82de8d352bff52ebbd3101adad7008046c6feb1eba24fef85608e2ed39c
2026-12-02 08:59:09 UTC  CROP  P30 P30_c03.jpg scan_box=1194,1662,1398,1760 size=700x336
2026-12-02 08:59:09 UTC  CROP  X01 X01_c01.jpg scan_box=1058,53,1435,155 size=700x189 on=G01
2026-12-02 08:59:10 UTC  CROP  P40 P40_c01.jpg scan_box=51,335,238,419 size=700x314 on=G01
2026-12-02 09:01:49 UTC  APPLY  places=27 changed=9 page_sha256=98177f89b8334a79727810b9a48158e38ba769d901d0f67ef008a155dae542fe answers_sha256=3b8e5788f103626ae8339c3fccba91af8a12c773458200f8db77720d3c86ab95 unknown_commands=2
2026-12-02 09:01:49 UTC  DONE  all conditions hold
2026-12-02 09:17:35 UTC  DONE  all conditions hold
```
