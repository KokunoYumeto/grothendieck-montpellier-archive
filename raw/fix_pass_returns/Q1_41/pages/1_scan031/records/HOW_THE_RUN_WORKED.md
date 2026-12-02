# How the run worked: Q1_41_1_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_41_1_031

Page: cote 1, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 10 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:08:48 UTC  PLACES  places=23 pictures=6 his=10 placed_by_map=26
2026-12-02 09:10:05 UTC  CROP  P01 P01_c01.jpg scan_box=250,66,433,127 size=700x233
2026-12-02 09:10:06 UTC  CROP  P02 P02_c01.jpg scan_box=490,41,915,155 size=700x188
2026-12-02 09:10:06 UTC  CROP  P03 P03_c01.jpg scan_box=708,178,1166,300 size=700x186
2026-12-02 09:10:06 UTC  CROP  P05 P05_c01.jpg scan_box=750,556,1097,629 size=700x147
2026-12-02 09:10:06 UTC  CROP  P06 P06_c01.jpg scan_box=586,695,928,810 size=700x235
2026-12-02 09:10:06 UTC  CROP  P06 P06_c02.jpg scan_box=965,696,1306,810 size=700x234
2026-12-02 09:10:06 UTC  CROP  P07 P07_c01.jpg scan_box=405,996,608,1074 size=700x269
2026-12-02 09:10:07 UTC  CROP  P09 P09_c01.jpg scan_box=1066,984,1224,1056 size=700x319
2026-12-02 09:10:07 UTC  CROP  P10 P10_c01.jpg scan_box=664,1072,1053,1186 size=700x205
2026-12-02 09:10:07 UTC  CROP  P10 P10_c02.jpg scan_box=1531,1068,1755,1156 size=700x275
2026-12-02 09:10:07 UTC  CROP  P11 P11_c01.jpg scan_box=1339,1191,1653,1285 size=700x210
2026-12-02 09:10:07 UTC  CROP  P12 P12_c01.jpg scan_box=733,1287,899,1404 size=700x493
2026-12-02 09:10:08 UTC  CROP  P14 P14_c01.jpg scan_box=769,1611,1099,1732 size=700x257
2026-12-02 09:10:08 UTC  CROP  P14 P14_c02.jpg scan_box=1130,1613,1497,1716 size=700x196
2026-12-02 09:10:08 UTC  CROP  P15 P15_c01.jpg scan_box=509,1740,1235,1853 size=700x109
2026-12-02 09:10:08 UTC  CROP  P16 P16_c01.jpg scan_box=525,1823,937,1963 size=700x238
2026-12-02 09:10:08 UTC  CROP  P16 P16_c02.jpg scan_box=925,1810,1187,1908 size=700x262
2026-12-02 09:10:09 UTC  CROP  P16 P16_c03.jpg scan_box=1324,1709,1621,1909 size=700x471
2026-12-02 09:10:09 UTC  CROP  P17 P17_c01.jpg scan_box=365,1987,778,2076 size=700x151
2026-12-02 09:10:09 UTC  CROP  P18 P18_c01.jpg scan_box=1450,2018,1742,2107 size=700x213
2026-12-02 09:10:09 UTC  CROP  P19 P19_c01.jpg scan_box=796,2120,1135,2213 size=700x192
2026-12-02 09:10:09 UTC  CROP  P21 P21_c01.jpg scan_box=1413,2094,1689,2183 size=700x226
2026-12-02 09:10:09 UTC  CROP  P22 P22_c01.jpg scan_box=1112,2216,1377,2328 size=700x296
2026-12-02 09:10:10 UTC  CROP  P23 P23_c01.jpg scan_box=673,2324,1044,2414 size=700x170
2026-12-02 09:10:10 UTC  CROP  P24 P24_c01.jpg scan_box=408,2421,696,2531 size=700x267
2026-12-02 09:10:10 UTC  CROP  P24 P24_c02.jpg scan_box=1085,2417,1340,2512 size=700x261
2026-12-02 09:10:10 UTC  CROP  P26 P26_c01.jpg scan_box=470,2505,1206,2585 size=700x76
2026-12-02 09:11:52 UTC  READINGS  places=23 letters=46 seen_sha256=a6bdeb8a8dd40d9d6da0c617f4e274341f218a59c30f94c677bd9dc92336b440
2026-12-02 09:13:39 UTC  CROP  P15 P15_c02.jpg scan_box=747,1754,1181,1822 size=700x110
2026-12-02 09:13:39 UTC  CROP  P23 P23_c02.jpg scan_box=398,2328,782,2424 size=700x175
2026-12-02 09:13:39 UTC  CROP  X01 X01_c01.jpg scan_box=1224,568,1360,638 size=700x360 on=G03
2026-12-02 09:17:26 UTC  APPLY  places=23 changed=9 page_sha256=59447edef72f936be609707b90081d956ec383d2aa3d6fb028536904bb672dba answers_sha256=c2c5cc3ffb13cfde40d7ea63e63cc1f585334d0774cdde163eb691621d861f7b unknown_commands=0
2026-12-02 09:17:26 UTC  DONE  all conditions hold
2026-12-02 09:26:14 UTC  APPLY  places=23 changed=9 page_sha256=fbf66180ea174f29c26166b1519960f6cb524f445e3607acce5c479acd4d18fc answers_sha256=4c193ae3e4700139c833206c5e8b225ad6115541c73d9ff1380cb398d75f4710 unknown_commands=0
2026-12-02 09:26:14 UTC  DONE  all conditions hold
2026-12-02 09:32:08 UTC  DONE  all conditions hold
```
