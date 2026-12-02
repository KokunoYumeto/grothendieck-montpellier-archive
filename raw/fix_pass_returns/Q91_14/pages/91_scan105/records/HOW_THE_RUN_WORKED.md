# How the run worked: Q91_14_91_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_14_91_105

Page: cote 91, scan 105. Written by tools/done.py from out/progress.log, 2026-12-02 09:41:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 9 |
| PLAIN | 2 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 14 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:48 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=34
2026-12-02 08:51:33 UTC  CROP  P03 P03_c01.jpg scan_box=662,160,728,245 size=544x700
2026-12-02 08:51:34 UTC  CROP  P06 P06_c01.jpg scan_box=556,586,653,649 size=700x455
2026-12-02 08:51:34 UTC  CROP  P07 P07_c01.jpg scan_box=839,659,906,737 size=601x700
2026-12-02 08:51:34 UTC  CROP  P08 P08_c01.jpg scan_box=1187,649,1335,751 size=700x482
2026-12-02 08:51:34 UTC  CROP  P09 P09_c01.jpg scan_box=311,754,507,829 size=700x268
2026-12-02 08:51:34 UTC  CROP  P10 P10_c01.jpg scan_box=1298,755,1593,829 size=700x176
2026-12-02 08:51:34 UTC  CROP  P11 P11_c01.jpg scan_box=487,822,697,907 size=700x283
2026-12-02 08:51:34 UTC  CROP  P12 P12_c01.jpg scan_box=1517,834,1633,909 size=700x453
2026-12-02 08:51:35 UTC  CROP  P12 P12_c02.jpg scan_box=334,928,578,1008 size=700x230
2026-12-02 08:51:35 UTC  CROP  P15 P15_c01.jpg scan_box=1196,1008,1349,1075 size=700x307
2026-12-02 08:51:35 UTC  CROP  P17 P17_c01.jpg scan_box=857,1044,1077,1139 size=700x302
2026-12-02 08:51:35 UTC  CROP  P18 P18_c01.jpg scan_box=942,1158,1165,1228 size=700x220
2026-12-02 08:51:35 UTC  CROP  P19 P19_c01.jpg scan_box=459,1244,745,1319 size=700x184
2026-12-02 08:51:35 UTC  CROP  P20 P20_c01.jpg scan_box=1344,1238,1520,1318 size=700x318
2026-12-02 08:51:35 UTC  CROP  P21 P21_c01.jpg scan_box=558,1474,793,1551 size=700x229
2026-12-02 08:51:36 UTC  CROP  P22 P22_c01.jpg scan_box=904,1547,1127,1637 size=700x283
2026-12-02 08:51:36 UTC  CROP  P24 P24_c01.jpg scan_box=497,1629,782,1726 size=700x238
2026-12-02 08:51:36 UTC  CROP  P26 P26_c01.jpg scan_box=1288,1684,1628,1743 size=700x121
2026-12-02 08:51:36 UTC  CROP  P27 P27_c01.jpg scan_box=436,1741,576,1821 size=700x400
2026-12-02 08:51:36 UTC  CROP  P29 P29_c01.jpg scan_box=473,1819,721,1880 size=700x172
2026-12-02 08:51:36 UTC  CROP  P31 P31_c01.jpg scan_box=579,1894,670,1959 size=700x500
2026-12-02 08:51:36 UTC  CROP  P32 P32_c01.jpg scan_box=1259,1945,1401,2007 size=700x306
2026-12-02 08:51:37 UTC  CROP  P34 P34_c01.jpg scan_box=491,2017,1095,2138 size=700x140
2026-12-02 08:51:37 UTC  CROP  P36 P36_c01.jpg scan_box=54,614,293,764 size=700x439 on=G02
2026-12-02 08:51:37 UTC  CROP  P37 P37_c01.jpg scan_box=1394,1987,1649,2058 size=700x195 on=G05
2026-12-02 08:51:37 UTC  CROP  P38 P38_c01.jpg scan_box=85,1782,300,2079 size=507x700 on=G05
2026-12-02 08:52:25 UTC  CROP  X01 X01_c01.jpg scan_box=1247,109,1513,216 size=700x282 on=G01
2026-12-02 08:52:25 UTC  CROP  P36 P36_c02.jpg scan_box=1095,2016,1647,2122 size=700x134 on=G05
2026-12-02 08:53:11 UTC  READINGS  places=30 letters=58 seen_sha256=82303471a0951d3c229a79406cb0047334dc25760343b3a803d931bff9cde09a
2026-12-02 08:55:20 UTC  CROP  P14 P14_c01.jpg scan_box=804,1002,1007,1070 size=700x234
2026-12-02 08:55:20 UTC  CROP  P25 P25_c01.jpg scan_box=1251,1646,1508,1705 size=700x161
2026-12-02 08:55:20 UTC  CROP  P38 P38_c02.jpg scan_box=1012,2035,1670,2128 size=700x99 on=G05
2026-12-02 08:55:21 UTC  CROP  P12 P12_c03.jpg scan_box=1497,818,1669,910 size=700x374 on=page.jpg
2026-12-02 08:58:02 UTC  APPLY  places=30 changed=14 page_sha256=fe50360b0675f9c622f266a4e163edbe28525602f44d6f31986b5146dea157c6 answers_sha256=6273dea71d6fbfda99952e3b70490188de16da300e244bf459ce1a9e83def51e unknown_commands=0
2026-12-02 08:58:02 UTC  DONE  all conditions hold
2026-12-02 09:41:54 UTC  DONE  all conditions hold
```
