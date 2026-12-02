# How the run worked: Q43_01_43_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q43_01_43_008

Page: cote 43, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 19 |

| decided by | places |
|---|---|
| INK | 15 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 20 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 23 |

Changed without a close-up: X01 (none (G07 x0.96)).

## The log

```
2026-12-02 08:25:58 UTC  PLACES  places=35 pictures=7 his=0 placed_by_map=41
2026-12-02 08:27:24 UTC  CROP  P02 P02_c01.jpg scan_box=276,159,705,222 size=700x103
2026-12-02 08:27:24 UTC  CROP  P04 P04_c01.jpg scan_box=1390,201,1563,258 size=700x231
2026-12-02 08:27:25 UTC  CROP  P06 P06_c01.jpg scan_box=1173,240,1241,294 size=700x556
2026-12-02 08:27:25 UTC  CROP  P07 P07_c01.jpg scan_box=1464,279,1638,328 size=700x197
2026-12-02 08:27:26 UTC  CROP  P08 P08_c01.jpg scan_box=457,306,821,389 size=700x160
2026-12-02 08:27:26 UTC  CROP  P09 P09_c01.jpg scan_box=862,343,954,393 size=700x380
2026-12-02 08:27:26 UTC  CROP  P10 P10_c01.jpg scan_box=1254,311,1459,396 size=700x290
2026-12-02 08:27:27 UTC  CROP  P11 P11_c01.jpg scan_box=1430,330,1507,413 size=649x700
2026-12-02 08:27:27 UTC  CROP  P12 P12_c01.jpg scan_box=532,410,907,513 size=700x192
2026-12-02 08:27:27 UTC  CROP  P13 P13_c01.jpg scan_box=440,672,717,782 size=700x278
2026-12-02 08:27:28 UTC  CROP  P13 P13_c02.jpg scan_box=841,643,1184,753 size=700x224
2026-12-02 08:27:28 UTC  CROP  P14 P14_c01.jpg scan_box=1030,434,1350,504 size=700x153
2026-12-02 08:27:29 UTC  CROP  P16 P16_c01.jpg scan_box=305,890,639,1050 size=700x335
2026-12-02 08:27:29 UTC  CROP  P17 P17_c01.jpg scan_box=518,1036,1259,1119 size=700x78
2026-12-02 08:27:29 UTC  CROP  P18 P18_c01.jpg scan_box=1303,1085,1634,1156 size=700x150
2026-12-02 08:27:30 UTC  CROP  P19 P19_c01.jpg scan_box=797,1111,1330,1207 size=700x126
2026-12-02 08:27:30 UTC  CROP  P20 P20_c01.jpg scan_box=318,1240,537,1306 size=700x211
2026-12-02 08:27:31 UTC  CROP  P21 P21_c01.jpg scan_box=1017,1187,1533,1315 size=700x174
2026-12-02 08:27:31 UTC  CROP  P22 P22_c01.jpg scan_box=1153,1310,1464,1437 size=700x286
2026-12-02 08:27:31 UTC  CROP  P23 P23_c01.jpg scan_box=920,1427,1270,1547 size=700x240
2026-12-02 08:27:32 UTC  CROP  P25 P25_c01.jpg scan_box=978,1548,1463,1657 size=700x157
2026-12-02 08:27:32 UTC  CROP  P26 P26_c01.jpg scan_box=707,1662,1324,1788 size=700x143
2026-12-02 08:27:33 UTC  CROP  P27 P27_c01.jpg scan_box=1341,1693,1434,1751 size=700x437
2026-12-02 08:27:33 UTC  CROP  P28 P28_c01.jpg scan_box=1592,1693,1748,1754 size=700x274
2026-12-02 08:27:33 UTC  CROP  P29 P29_c01.jpg scan_box=971,1794,1363,1895 size=700x180
2026-12-02 08:27:34 UTC  CROP  P30 P30_c01.jpg scan_box=1394,1818,1470,1877 size=700x543
2026-12-02 08:27:34 UTC  CROP  P31 P31_c01.jpg scan_box=950,1883,1248,1984 size=700x237
2026-12-02 08:27:35 UTC  CROP  P32 P32_c01.jpg scan_box=533,2003,790,2097 size=700x256
2026-12-02 08:27:35 UTC  CROP  P33 P33_c01.jpg scan_box=795,2016,899,2085 size=700x464
2026-12-02 08:27:35 UTC  CROP  P34 P34_c01.jpg scan_box=1295,1979,1699,2073 size=700x163
2026-12-02 08:27:36 UTC  CROP  P36 P36_c01.jpg scan_box=814,2111,880,2160 size=700x520
2026-12-02 08:27:36 UTC  CROP  P37 P37_c01.jpg scan_box=1082,2079,1380,2165 size=700x202
2026-12-02 08:27:36 UTC  CROP  P38 P38_c01.jpg scan_box=380,2147,1022,2224 size=700x84
2026-12-02 08:27:37 UTC  CROP  P41 P41_c01.jpg scan_box=1337,2138,1742,2224 size=700x149
2026-12-02 08:27:37 UTC  CROP  P42 P42_c01.jpg scan_box=52,2073,304,2218 size=700x403 on=G07
2026-12-02 08:27:38 UTC  CROP  P43 P43_c01.jpg scan_box=166,739,807,859 size=700x131 on=page.jpg
2026-12-02 08:29:25 UTC  READINGS  places=35 letters=68 seen_sha256=66ab18c5dc7c83a24fb62f87d497a114d3084bf5e678020a13327b6121ad94b1
2026-12-02 08:30:05 UTC  CROP  P12 P12_c02.jpg scan_box=431,486,532,567 size=700x561
2026-12-02 08:30:05 UTC  CROP  P13 P13_c03.jpg scan_box=542,635,630,681 size=700x366
2026-12-02 08:30:05 UTC  CROP  P42 P42_c02.jpg scan_box=1254,689,1723,800 size=700x166 on=G03
2026-12-02 08:30:06 UTC  CROP  P43 P43_c02.jpg scan_box=65,2075,300,2196 size=700x360 on=G07
2026-12-02 08:33:11 UTC  APPLY  places=35 changed=13 page_sha256=1823ae4f86f87ed5bf9b71ddf03526b8c2a9507a83743ea643ceb2d9baab438e answers_sha256=a412d3b1812893bd3ac542cc8fac2c22319d7eb883cb8e812f0ccfde853395c1 unknown_commands=0
2026-12-02 08:33:12 UTC  DONE  all conditions hold
2026-12-02 09:01:28 UTC  DONE  all conditions hold
```
