# How the run worked: P78_11_78_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_11_78_058

Page: cote 78, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 08:23:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:12:18 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=23
2026-12-02 08:13:47 UTC  CROP  P02 P02_c01.jpg scan_box=1521,44,1630,133 size=700x572
2026-12-02 08:13:47 UTC  CROP  P03 P03_c01.jpg scan_box=1037,130,1184,235 size=700x500
2026-12-02 08:13:48 UTC  CROP  P06 P06_c01.jpg scan_box=436,506,662,682 size=700x545
2026-12-02 08:13:48 UTC  CROP  P06 P06_c02.jpg scan_box=594,500,870,661 size=700x408
2026-12-02 08:13:48 UTC  CROP  P06 P06_c03.jpg scan_box=860,498,1294,595 size=700x156
2026-12-02 08:13:48 UTC  CROP  P07 P07_c01.jpg scan_box=382,663,639,748 size=700x232
2026-12-02 08:13:48 UTC  CROP  P08 P08_c01.jpg scan_box=669,659,822,743 size=700x384
2026-12-02 08:13:48 UTC  CROP  P11 P11_c01.jpg scan_box=435,852,648,1041 size=700x621
2026-12-02 08:13:48 UTC  CROP  P11 P11_c02.jpg scan_box=624,801,1051,989 size=700x308
2026-12-02 08:13:49 UTC  CROP  P12 P12_c01.jpg scan_box=477,1163,701,1275 size=700x350
2026-12-02 08:13:49 UTC  CROP  P13 P13_c01.jpg scan_box=819,1160,1034,1276 size=700x378
2026-12-02 08:13:49 UTC  CROP  P14 P14_c01.jpg scan_box=470,1288,849,1539 size=700x464 on=page.jpg
2026-12-02 08:13:49 UTC  CROP  P16 P16_c01.jpg scan_box=626,1276,853,1504 size=697x700 on=page.jpg
2026-12-02 08:13:49 UTC  CROP  P17 P17_c01.jpg scan_box=475,1478,560,1543 size=700x535
2026-12-02 08:13:49 UTC  CROP  P18 P18_c01.jpg scan_box=647,1459,715,1529 size=680x700
2026-12-02 08:13:49 UTC  CROP  P19 P19_c01.jpg scan_box=554,1438,634,1490 size=700x455
2026-12-02 08:13:50 UTC  CROP  P20 P20_c01.jpg scan_box=630,1383,734,1464 size=700x545 on=page.jpg
2026-12-02 08:13:50 UTC  CROP  P21 P21_c01.jpg scan_box=245,1651,572,1737 size=700x184
2026-12-02 08:13:50 UTC  CROP  P22 P22_c01.jpg scan_box=546,1642,685,1718 size=700x383
2026-12-02 08:13:50 UTC  CROP  P23 P23_c01.jpg scan_box=884,1699,1019,1759 size=700x311
2026-12-02 08:13:50 UTC  CROP  P24 P24_c01.jpg scan_box=1310,1691,1428,1758 size=700x397
2026-12-02 08:13:50 UTC  CROP  P25 P25_c01.jpg scan_box=217,1792,574,1905 size=700x222
2026-12-02 08:13:51 UTC  CROP  P27 P27_c01.jpg scan_box=1462,1787,1589,1871 size=700x463
2026-12-02 08:13:51 UTC  CROP  P29 P29_c01.jpg scan_box=739,2050,931,2145 size=700x346
2026-12-02 08:13:51 UTC  CROP  P29 P29_c02.jpg scan_box=1275,2060,1453,2137 size=700x303
2026-12-02 08:13:51 UTC  CROP  P30 P30_c01.jpg scan_box=1199,2248,1400,2307 size=700x205
2026-12-02 08:16:51 UTC  READINGS  places=23 letters=45 seen_sha256=96053b547cbfc4371d5f1ec74de595214134bd869e34d1d8cf650cf5e7379a93
2026-12-02 08:18:35 UTC  CROP  P06 P06_c04.jpg scan_box=737,539,870,667 size=700x674
2026-12-02 08:20:56 UTC  APPLY  places=23 changed=9 page_sha256=ea1306ab43a08eb0195c98b498441f02310c8ace008234cccfd5a9eb413b0864 answers_sha256=4d50725e8f7f3cc8bd709196bfb4280e7c8ccc1099ae656fef709a761a13005d unknown_commands=0
2026-12-02 08:20:56 UTC  DONE  all conditions hold
2026-12-02 08:23:32 UTC  DONE  all conditions hold
```
