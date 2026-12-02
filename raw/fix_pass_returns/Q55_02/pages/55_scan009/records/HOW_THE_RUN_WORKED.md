# How the run worked: Q55_02_55_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q55_02_55_009

Page: cote 55, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:08:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 18 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 28 |
| medium | 3 |

Flags (out/flags.tsv): 9.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 15 |
| kept, without a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:38:21 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=36
2026-12-02 08:40:43 UTC  CROP  X01 X01_c01.jpg scan_box=749,1895,1179,2092 size=700x321 on=page.jpg
2026-12-02 08:40:43 UTC  CROP  P06 P06_c01.jpg scan_box=141,1737,300,1840 size=700x453 on=page.jpg
2026-12-02 08:40:43 UTC  CROP  P07 P07_c01.jpg scan_box=1326,1701,1524,1753 size=700x184 on=G05
2026-12-02 08:40:43 UTC  CROP  P09 P09_c01.jpg scan_box=914,1697,1035,1755 size=700x336 on=G05
2026-12-02 08:40:44 UTC  CROP  P10 P10_c01.jpg scan_box=30,1688,264,1754 size=700x197 on=G05
2026-12-02 08:40:44 UTC  CROP  P11 P11_c01.jpg scan_box=997,1632,1342,1692 size=700x122 on=G05
2026-12-02 08:40:44 UTC  CROP  P16 P16_c01.jpg scan_box=1153,1261,1528,1328 size=700x125 on=G04
2026-12-02 08:40:44 UTC  CROP  P20 P20_c01.jpg scan_box=1116,906,1366,963 size=700x160 on=G03
2026-12-02 08:40:45 UTC  CROP  P21 P21_c01.jpg scan_box=1126,853,1325,903 size=700x176 on=G03
2026-12-02 08:40:45 UTC  CROP  P22 P22_c01.jpg scan_box=832,850,1109,905 size=700x139 on=G03
2026-12-02 08:40:45 UTC  CROP  P25 P25_c01.jpg scan_box=52,720,217,786 size=700x280 on=G03
2026-12-02 08:40:45 UTC  CROP  P26 P26_c01.jpg scan_box=129,666,792,717 size=700x54 on=G03
2026-12-02 08:40:45 UTC  CROP  P27 P27_c01.jpg scan_box=564,592,795,648 size=700x170 on=G02
2026-12-02 08:40:45 UTC  CROP  P28 P28_c01.jpg scan_box=1058,522,1309,585 size=700x176 on=G02
2026-12-02 08:40:46 UTC  CROP  P32 P32_c01.jpg scan_box=29,396,181,460 size=700x295 on=G01
2026-12-02 08:40:46 UTC  CROP  P37 P37_c01.jpg scan_box=1439,1430,1711,1604 size=700x448 on=page.jpg
2026-12-02 08:40:46 UTC  CROP  P38 P38_c01.jpg scan_box=1529,1439,1685,1582 size=700x642 on=M01
2026-12-02 08:40:46 UTC  CROP  X02 X02_c01.jpg scan_box=805,728,1211,793 size=700x112 on=G03
2026-12-02 08:42:12 UTC  READINGS  places=31 letters=61 seen_sha256=8ad099f95aafe1b47e2301e5a0e79e58d4998fad8b0e1c3b7206975d3321e7ae
2026-12-02 08:43:11 UTC  CROP  P16 P16_c02.jpg scan_box=1268,1270,1333,1326 size=700x603 on=G04
2026-12-02 08:43:11 UTC  CROP  X01 X01_c02.jpg scan_box=0,1898,505,2013 size=700x159 on=page.jpg
2026-12-02 08:43:11 UTC  CROP  P04 P04_c01.jpg scan_box=1123,1835,1491,1923 size=700x167 on=page.jpg
2026-12-02 08:44:49 UTC  APPLY  places=31 changed=2 page_sha256=d8887b5ce843f50e353bde0baad824b18cc4fa73309712a01cf4545374c46dd7 answers_sha256=622145800362108222dec4ddf8e865b4421433fdd8b41a42e4c4927694a47f64 unknown_commands=0
2026-12-02 08:44:49 UTC  DONE  all conditions hold
2026-12-02 09:08:34 UTC  DONE  all conditions hold
```
