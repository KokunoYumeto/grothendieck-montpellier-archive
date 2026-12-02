# How the run worked: Q22_03_22_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_03_22_018

Page: cote 22, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 09:21:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 12 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 8 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:20 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=27
2026-12-02 08:43:08 UTC  CROP  P01 P01_c01.jpg scan_box=428,169,504,243 size=700x682
2026-12-02 08:43:09 UTC  CROP  P02 P02_c01.jpg scan_box=224,252,471,319 size=700x190
2026-12-02 08:43:09 UTC  CROP  P04 P04_c01.jpg scan_box=537,527,722,610 size=700x314
2026-12-02 08:43:09 UTC  CROP  P06 P06_c01.jpg scan_box=310,826,370,892 size=636x700
2026-12-02 08:43:09 UTC  CROP  P07 P07_c01.jpg scan_box=412,809,624,884 size=700x248
2026-12-02 08:43:09 UTC  CROP  P09 P09_c01.jpg scan_box=627,902,680,961 size=629x700
2026-12-02 08:43:09 UTC  CROP  P10 P10_c01.jpg scan_box=604,1053,666,1122 size=629x700
2026-12-02 08:43:10 UTC  CROP  P11 P11_c01.jpg scan_box=700,1039,954,1126 size=700x240
2026-12-02 08:43:10 UTC  CROP  P13 P13_c01.jpg scan_box=270,1129,319,1196 size=512x700
2026-12-02 08:43:10 UTC  CROP  P16 P16_c01.jpg scan_box=1117,1217,1217,1269 size=700x364
2026-12-02 08:43:10 UTC  CROP  P17 P17_c01.jpg scan_box=722,1327,1011,1385 size=700x140
2026-12-02 08:43:10 UTC  CROP  P17 P17_c02.jpg scan_box=1414,1324,1672,1392 size=700x184
2026-12-02 08:43:10 UTC  CROP  P19 P19_c01.jpg scan_box=505,1555,705,1622 size=700x234
2026-12-02 08:43:11 UTC  CROP  P20 P20_c01.jpg scan_box=930,1537,1075,1616 size=700x381
2026-12-02 08:43:11 UTC  CROP  P21 P21_c01.jpg scan_box=209,1765,273,1833 size=659x700
2026-12-02 08:43:11 UTC  CROP  P24 P24_c01.jpg scan_box=916,2058,984,2120 size=700x638
2026-12-02 08:43:11 UTC  CROP  P25 P25_c01.jpg scan_box=1548,2060,1609,2124 size=667x700
2026-12-02 08:43:11 UTC  CROP  P26 P26_c01.jpg scan_box=353,2096,421,2162 size=700x679
2026-12-02 08:43:11 UTC  CROP  P27 P27_c01.jpg scan_box=85,2118,170,2174 size=700x461
2026-12-02 08:43:11 UTC  CROP  P29 P29_c01.jpg scan_box=16,1662,203,1890 size=574x700 on=G07
2026-12-02 08:43:12 UTC  CROP  P29 P29_c02.jpg scan_box=15,1861,201,2134 size=477x700 on=G07
2026-12-02 08:43:12 UTC  CROP  X01 X01_c01.jpg scan_box=1280,308,1565,382 size=700x182 on=G01
2026-12-02 08:44:32 UTC  READINGS  places=19 letters=38 seen_sha256=a087b14728d26a330834a4df7932d1df26c6b1adea0ee7b6dbf38d8da06a8071
2026-12-02 08:45:14 UTC  CROP  X02 X02_c01.jpg scan_box=356,729,430,821 size=563x700 on=G03
2026-12-02 08:46:32 UTC  APPLY  places=19 changed=15 page_sha256=11e8a3a1b4cc3fc400bafa2ebced93e003054ca0e95b1f8bbdda1c302664a62f answers_sha256=930c4a3a4d2256a42b4094c2f15ed4a066654fd7d5e9677ffd616d4387cb9f12 unknown_commands=0
2026-12-02 08:46:32 UTC  DONE  all conditions hold
2026-12-02 09:21:38 UTC  DONE  all conditions hold
```
