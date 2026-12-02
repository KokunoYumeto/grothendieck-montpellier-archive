# How the run worked: Q33_06_33_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_06_33_088

Page: cote 33, scan 88. Written by tools/done.py from out/progress.log, 2026-12-02 10:06:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:35:15 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=17
2026-12-02 09:36:30 UTC  CROP  P01 P01_c01.jpg scan_box=252,87,473,183 size=700x304
2026-12-02 09:36:31 UTC  CROP  P02 P02_c01.jpg scan_box=1177,96,1587,188 size=700x157
2026-12-02 09:36:31 UTC  CROP  P04 P04_c01.jpg scan_box=944,402,1408,484 size=700x124
2026-12-02 09:36:31 UTC  CROP  P06 P06_c01.jpg scan_box=785,579,896,667 size=700x555
2026-12-02 09:36:31 UTC  CROP  P07 P07_c01.jpg scan_box=244,729,489,804 size=700x214
2026-12-02 09:36:32 UTC  CROP  P08 P08_c01.jpg scan_box=1154,697,1232,769 size=700x646
2026-12-02 09:36:32 UTC  CROP  P09 P09_c01.jpg scan_box=725,1150,821,1222 size=700x525
2026-12-02 09:36:32 UTC  CROP  P10 P10_c01.jpg scan_box=304,1249,654,1356 size=700x214
2026-12-02 09:36:32 UTC  CROP  P11 P11_c01.jpg scan_box=295,1441,430,1520 size=700x410
2026-12-02 09:36:32 UTC  CROP  P12 P12_c01.jpg scan_box=253,1515,343,1587 size=700x560
2026-12-02 09:36:33 UTC  CROP  P13 P13_c01.jpg scan_box=1289,1398,1530,1593 size=700x566
2026-12-02 09:36:33 UTC  CROP  P14 P14_c01.jpg scan_box=564,1615,776,1730 size=700x380
2026-12-02 09:36:33 UTC  CROP  P14 P14_c02.jpg scan_box=806,1616,911,1693 size=700x513
2026-12-02 09:36:33 UTC  CROP  P14 P14_c03.jpg scan_box=1230,1586,1556,1682 size=700x206
2026-12-02 09:36:34 UTC  CROP  P15 P15_c01.jpg scan_box=981,1701,1244,1768 size=700x178
2026-12-02 09:36:34 UTC  CROP  P15 P15_c02.jpg scan_box=1246,1693,1578,1747 size=700x114
2026-12-02 09:36:34 UTC  CROP  P16 P16_c01.jpg scan_box=569,1807,784,1905 size=700x319
2026-12-02 09:36:34 UTC  CROP  P16 P16_c02.jpg scan_box=822,1797,921,1880 size=700x587
2026-12-02 09:36:34 UTC  CROP  P16 P16_c03.jpg scan_box=1241,1754,1610,1862 size=700x205
2026-12-02 09:36:34 UTC  CROP  P17 P17_c01.jpg scan_box=981,1876,1287,1974 size=700x224
2026-12-02 09:36:35 UTC  CROP  P17 P17_c02.jpg scan_box=1307,1870,1613,1960 size=700x206
2026-12-02 09:38:07 UTC  CROP  P10 P10_c02.jpg scan_box=1336,1104,1613,1195 size=700x230
2026-12-02 09:38:07 UTC  CROP  P10 P10_c03.jpg scan_box=724,1229,1009,1323 size=700x231
2026-12-02 09:38:07 UTC  READINGS  places=16 letters=32 seen_sha256=c42155b5e491b06bff86f2b88bde6cfb5c9509c65d5de57ffdb71e0d3bbea35f
2026-12-02 09:39:51 UTC  APPLY  places=16 changed=11 page_sha256=1f9cc82718412d9675a8f3721e3113d2fc51bc9ada02f9f8b7c6061867d97d1d answers_sha256=6d1c9bb471a5ebc73e2fe1071acf8aa88ce9e1687ada5cb75254bbf5587e243e unknown_commands=0
2026-12-02 09:39:51 UTC  DONE  all conditions hold
2026-12-02 09:57:55 UTC  READINGS  places=16 letters=32 seen_sha256=45ba0164cd5615bfe77a296e2c578229d02c2ddc239a5de70eaf5db3ac003f78
2026-12-02 09:57:55 UTC  APPLY  places=16 changed=11 page_sha256=1f9cc82718412d9675a8f3721e3113d2fc51bc9ada02f9f8b7c6061867d97d1d answers_sha256=6d1c9bb471a5ebc73e2fe1071acf8aa88ce9e1687ada5cb75254bbf5587e243e unknown_commands=0
2026-12-02 09:57:55 UTC  DONE  all conditions hold
2026-12-02 10:06:40 UTC  DONE  all conditions hold
```
