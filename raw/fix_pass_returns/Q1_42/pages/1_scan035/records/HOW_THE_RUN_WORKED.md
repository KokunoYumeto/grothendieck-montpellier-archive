# How the run worked: Q1_42_1_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_42_1_035

Page: cote 1, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 09:14:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SKELETON | 9 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 18 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 20 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:35:57 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=30
2026-12-02 08:37:25 UTC  CROP  P01 P01_c01.jpg scan_box=197,43,813,111 size=700x77
2026-12-02 08:37:25 UTC  CROP  P04 P04_c01.jpg scan_box=1133,405,1660,480 size=700x100
2026-12-02 08:37:25 UTC  CROP  P06 P06_c01.jpg scan_box=1091,490,1237,553 size=700x302
2026-12-02 08:37:25 UTC  CROP  P07 P07_c01.jpg scan_box=915,569,1064,660 size=700x428
2026-12-02 08:37:25 UTC  CROP  P07 P07_c02.jpg scan_box=1081,533,1361,624 size=700x228
2026-12-02 08:37:26 UTC  CROP  P08 P08_c01.jpg scan_box=797,682,951,758 size=700x345
2026-12-02 08:37:26 UTC  CROP  P09 P09_c01.jpg scan_box=1163,717,1275,805 size=700x550
2026-12-02 08:37:26 UTC  CROP  P11 P11_c01.jpg scan_box=711,964,806,1040 size=700x560 on=G03
2026-12-02 08:37:26 UTC  CROP  P12 P12_c01.jpg scan_box=1033,1026,1384,1111 size=700x170
2026-12-02 08:37:27 UTC  CROP  P13 P13_c01.jpg scan_box=303,1149,638,1241 size=700x192
2026-12-02 08:37:27 UTC  CROP  P14 P14_c01.jpg scan_box=1312,1158,1566,1259 size=700x278
2026-12-02 08:37:27 UTC  CROP  P16 P16_c01.jpg scan_box=685,1267,856,1343 size=700x311
2026-12-02 08:37:27 UTC  CROP  P17 P17_c01.jpg scan_box=923,1489,1176,1569 size=700x221
2026-12-02 08:37:27 UTC  CROP  P19 P19_c01.jpg scan_box=805,1737,894,1816 size=700x621
2026-12-02 08:37:28 UTC  CROP  P19 P19_c02.jpg scan_box=1190,1728,1292,1804 size=700x522
2026-12-02 08:37:28 UTC  CROP  P21 P21_c01.jpg scan_box=1355,1799,1719,1914 size=700x221
2026-12-02 08:37:28 UTC  CROP  P23 P23_c01.jpg scan_box=1003,1913,1681,2020 size=700x110
2026-12-02 08:37:28 UTC  CROP  P26 P26_c01.jpg scan_box=1526,2004,1721,2074 size=700x251
2026-12-02 08:37:29 UTC  CROP  P28 P28_c01.jpg scan_box=373,2136,1058,2186 size=700x51
2026-12-02 08:37:29 UTC  CROP  P29 P29_c01.jpg scan_box=1083,2115,1302,2188 size=700x233
2026-12-02 08:37:29 UTC  CROP  P30 P30_c01.jpg scan_box=1395,2074,1680,2162 size=700x216
2026-12-02 08:37:29 UTC  CROP  P32 P32_c01.jpg scan_box=11,145,173,685 size=210x700
2026-12-02 08:37:29 UTC  CROP  P32 P32_c02.jpg scan_box=39,712,161,1011 size=286x700
2026-12-02 08:37:30 UTC  CROP  P33 P33_c01.jpg scan_box=43,1034,216,1649 size=197x700
2026-12-02 08:37:30 UTC  CROP  P35 P35_c01.jpg scan_box=31,1672,319,2117 size=453x700
2026-12-02 08:38:33 UTC  CROP  P32 P32_c03.jpg scan_box=25,125,408,213 size=700x161 on=G01
2026-12-02 08:38:33 UTC  CROP  P12 P12_c02.jpg scan_box=1266,1037,1509,1115 size=700x225
2026-12-02 08:38:34 UTC  CROP  P23 P23_c02.jpg scan_box=1416,1902,1652,1972 size=700x208
2026-12-02 08:38:34 UTC  CROP  P07 P07_c03.jpg scan_box=532,579,799,673 size=700x246
2026-12-02 08:38:34 UTC  CROP  P35 P35_c02.jpg scan_box=55,735,177,984 size=343x700 on=page.jpg
2026-12-02 08:40:05 UTC  READINGS  places=26 letters=50 seen_sha256=1c4aea36e17bd7eec6a1c5106e81ebea2849b08388abeb03eb373a7379bb3acc
2026-12-02 08:41:10 UTC  CROP  P33 P33_c02.jpg scan_box=1324,1798,1721,1904 size=700x187 on=G04
2026-12-02 08:41:10 UTC  CROP  P25 P25_c01.jpg scan_box=1075,2003,1436,2079 size=700x147
2026-12-02 08:43:41 UTC  APPLY  places=26 changed=3 page_sha256=50dac8840c2c999d8e9af0b75c74712e49398111d70b1a8073d371581f4cff56 answers_sha256=4f0af7ae3964cc121318cd9c4ed7b9c7e3f3774c4d7a33f6a3c4616dd6f97569 unknown_commands=0
2026-12-02 08:43:41 UTC  DONE  all conditions hold
2026-12-02 09:14:12 UTC  DONE  all conditions hold
```
