# How the run worked: Q101_05_101_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_05_101_031

Page: cote 101, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:53:27 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=23
2026-12-02 11:55:42 UTC  CROP  P01 P01_c01.jpg scan_box=269,256,597,367 size=700x237
2026-12-02 11:55:42 UTC  CROP  P02 P02_c01.jpg scan_box=1283,389,1609,518 size=700x277
2026-12-02 11:55:42 UTC  CROP  P02 P02_c02.jpg scan_box=671,614,1069,719 size=700x185
2026-12-02 11:55:42 UTC  CROP  P03 P03_c01.jpg scan_box=894,721,1222,804 size=700x177
2026-12-02 11:55:42 UTC  CROP  P04 P04_c01.jpg scan_box=467,830,776,912 size=700x186
2026-12-02 11:55:43 UTC  CROP  P04 P04_c02.jpg scan_box=901,828,1239,907 size=700x164
2026-12-02 11:55:43 UTC  CROP  P05 P05_c01.jpg scan_box=482,919,873,1010 size=700x163
2026-12-02 11:55:43 UTC  CROP  P06 P06_c01.jpg scan_box=369,1003,667,1079 size=700x179
2026-12-02 11:55:43 UTC  CROP  P07 P07_c01.jpg scan_box=369,1095,995,1150 size=700x62
2026-12-02 11:55:43 UTC  CROP  P07 P07_c02.jpg scan_box=1044,1059,1718,1116 size=700x59
2026-12-02 11:55:43 UTC  CROP  P08 P08_c01.jpg scan_box=1035,1174,1663,1268 size=700x105
2026-12-02 11:55:44 UTC  CROP  P09 P09_c01.jpg scan_box=413,1349,1013,1450 size=700x118
2026-12-02 11:55:44 UTC  CROP  P09 P09_c02.jpg scan_box=1066,1348,1466,1443 size=700x166
2026-12-02 11:55:44 UTC  CROP  P10 P10_c01.jpg scan_box=413,1446,803,1531 size=700x153
2026-12-02 11:55:44 UTC  CROP  P11 P11_c01.jpg scan_box=524,1545,835,1633 size=700x198
2026-12-02 11:55:44 UTC  CROP  P12 P12_c01.jpg scan_box=534,1631,910,1709 size=700x145
2026-12-02 11:55:44 UTC  CROP  P13 P13_c01.jpg scan_box=446,1694,736,1781 size=700x210
2026-12-02 11:55:45 UTC  CROP  P14 P14_c01.jpg scan_box=1159,1647,1226,1742 size=494x700
2026-12-02 11:55:45 UTC  CROP  P15 P15_c01.jpg scan_box=343,1774,628,1907 size=700x327
2026-12-02 11:55:45 UTC  CROP  P16 P16_c01.jpg scan_box=1040,1769,1301,1887 size=700x316
2026-12-02 11:55:45 UTC  CROP  P17 P17_c01.jpg scan_box=1488,1824,1657,1874 size=700x207
2026-12-02 11:55:45 UTC  CROP  P18 P18_c01.jpg scan_box=380,1916,631,1959 size=700x120
2026-12-02 11:55:46 UTC  CROP  P19 P19_c01.jpg scan_box=775,1912,1133,2020 size=700x211
2026-12-02 11:55:46 UTC  CROP  P20 P20_c01.jpg scan_box=1208,1859,1712,1924 size=700x90
2026-12-02 11:55:46 UTC  CROP  P20 P20_c02.jpg scan_box=1209,1924,1697,1982 size=700x83
2026-12-02 11:55:46 UTC  CROP  P21 P21_c01.jpg scan_box=597,2061,950,2116 size=700x109
2026-12-02 11:55:47 UTC  CROP  P22 P22_c01.jpg scan_box=570,2101,961,2164 size=700x113
2026-12-02 11:55:47 UTC  CROP  P23 P23_c01.jpg scan_box=602,2160,781,2216 size=700x219
2026-12-02 11:56:56 UTC  CROP  P07 P07_c03.jpg scan_box=1463,1058,1721,1106 size=700x130
2026-12-02 11:56:56 UTC  CROP  P21 P21_c02.jpg scan_box=681,2060,758,2104 size=700x400
2026-12-02 11:56:56 UTC  CROP  P20 P20_c03.jpg scan_box=1540,1858,1728,1931 size=700x272
2026-12-02 11:58:17 UTC  READINGS  places=23 letters=45 seen_sha256=0e1e908d82e818159e4a56132eeed98c62e20245f4ae765de2d88eda0a2cbd45
2026-12-02 11:59:06 UTC  CROP  P09 P09_c03.jpg scan_box=843,1281,1138,1349 size=700x161 on=G03
2026-12-02 12:02:36 UTC  APPLY  places=23 changed=4 page_sha256=94f45548910bc726bbcf61fe47b994f0c49e8e08b40ad70376d5a84484889da0 answers_sha256=d2a60dfe6f6fe640855017a47b26253eca099794f733cef471ca53256a199a7d unknown_commands=0
2026-12-02 12:02:36 UTC  DONE  all conditions hold
2026-12-02 12:05:18 UTC  DONE  all conditions hold
```
