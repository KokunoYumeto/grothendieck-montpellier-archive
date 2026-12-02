# How the run worked: Q132_04_132_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_04_132_020

Page: cote 132, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 5 |
| PLAIN | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 22 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 6 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:35:33 UTC  PLACES  places=30 pictures=8 his=0 placed_by_map=43
2026-12-02 08:44:02 UTC  CROP  P01 P01_c01.jpg scan_box=76,16,164,100 size=700x668 on=page.jpg
2026-12-02 08:44:03 UTC  CROP  P02 P02_c01.jpg scan_box=338,245,531,309 size=700x232
2026-12-02 08:44:03 UTC  CROP  P03 P03_c01.jpg scan_box=435,354,543,428 size=700x480
2026-12-02 08:44:03 UTC  CROP  P05 P05_c01.jpg scan_box=1275,326,1491,442 size=700x376
2026-12-02 08:44:03 UTC  CROP  P08 P08_c01.jpg scan_box=969,469,1091,536 size=700x384 on=G01
2026-12-02 08:44:03 UTC  CROP  P10 P10_c01.jpg scan_box=944,536,1240,616 size=700x189
2026-12-02 08:44:03 UTC  CROP  P12 P12_c01.jpg scan_box=1233,608,1637,684 size=700x132
2026-12-02 08:44:04 UTC  CROP  P15 P15_c01.jpg scan_box=619,785,693,861 size=682x700
2026-12-02 08:44:04 UTC  CROP  P16 P16_c01.jpg scan_box=994,894,1050,939 size=700x562
2026-12-02 08:44:04 UTC  CROP  P18 P18_c01.jpg scan_box=1035,1006,1244,1078 size=700x241
2026-12-02 08:44:04 UTC  CROP  P21 P21_c01.jpg scan_box=619,1131,748,1181 size=700x271
2026-12-02 08:44:04 UTC  CROP  P23 P23_c01.jpg scan_box=260,1205,350,1275 size=700x544
2026-12-02 08:44:04 UTC  CROP  P24 P24_c01.jpg scan_box=837,1204,1085,1276 size=700x203
2026-12-02 08:44:05 UTC  CROP  P20 P20_c01.jpg scan_box=1434,1057,1655,1119 size=700x196
2026-12-02 08:44:05 UTC  CROP  P34 P34_c01.jpg scan_box=1139,1586,1665,1670 size=700x112
2026-12-02 08:44:05 UTC  CROP  P35 P35_c01.jpg scan_box=648,1777,933,1843 size=700x162
2026-12-02 08:44:05 UTC  CROP  P36 P36_c01.jpg scan_box=1344,1810,1577,1891 size=700x243
2026-12-02 08:44:05 UTC  CROP  P37 P37_c01.jpg scan_box=1275,1862,1582,1943 size=700x185
2026-12-02 08:44:05 UTC  CROP  P38 P38_c01.jpg scan_box=10,1894,405,2292 size=695x700 on=M01
2026-12-02 08:44:06 UTC  CROP  P40 P40_c01.jpg scan_box=645,2231,745,2312 size=700x567
2026-12-02 08:44:06 UTC  CROP  P41 P41_c01.jpg scan_box=969,2228,1128,2323 size=700x418
2026-12-02 08:44:06 UTC  CROP  P42 P42_c01.jpg scan_box=1452,2238,1549,2305 size=700x484
2026-12-02 08:44:06 UTC  CROP  P43 P43_c01.jpg scan_box=592,2306,943,2349 size=700x86
2026-12-02 08:44:06 UTC  CROP  P46 P46_c01.jpg scan_box=38,1645,405,1922 size=700x528
2026-12-02 08:44:06 UTC  CROP  P46 P46_c02.jpg scan_box=18,1830,370,2070 size=700x477
2026-12-02 08:46:16 UTC  READINGS  places=30 letters=60 seen_sha256=c657f080dc6db7e02e56f8a7fed42d8472e209fca2d15172b35271f0c63a8e80
2026-12-02 08:46:54 UTC  CROP  P34 P34_c02.jpg scan_box=1249,1593,1466,1658 size=700x210
2026-12-02 08:46:54 UTC  CROP  P43 P43_c02.jpg scan_box=969,2267,1247,2349 size=700x206
2026-12-02 08:46:54 UTC  CROP  X01 X01_c01.jpg scan_box=1592,1297,1657,1356 size=700x635 on=G04
2026-12-02 08:46:54 UTC  CROP  X02 X02_c01.jpg scan_box=859,1645,957,1711 size=700x471 on=G05
2026-12-02 08:46:55 UTC  CROP  P46 P46_c03.jpg scan_box=332,1600,465,1704 size=700x547 on=page.jpg
2026-12-02 08:48:20 UTC  CROP  P02 P02_c02.jpg scan_box=548,245,723,312 size=700x268
2026-12-02 08:48:20 UTC  CROP  X03 X03_c01.jpg scan_box=478,1227,572,1280 size=700x395 on=G04
2026-12-02 08:50:31 UTC  APPLY  places=30 changed=21 page_sha256=1f65d73aa412f3518970bf8a14b47b977c20551f88bfbd282f6b70e76b42de0a answers_sha256=34322ab5b43787a2951a9f82b5d098abb2a1a00773bc72a9a837a4b6222f6c4b unknown_commands=0
2026-12-02 08:50:31 UTC  DONE  all conditions hold
2026-12-02 09:19:52 UTC  DONE  all conditions hold
```
