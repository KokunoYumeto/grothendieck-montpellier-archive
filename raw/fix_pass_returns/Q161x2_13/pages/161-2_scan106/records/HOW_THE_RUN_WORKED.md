# How the run worked: Q161x2_13_161-2_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_13_161-2_106

Page: cote 161-2, scan 106. Written by tools/done.py from out/progress.log, 2026-12-02 09:04:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 28 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 26 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:46:29 UTC  PLACES  places=35 pictures=7 his=0 placed_by_map=40
2026-12-02 08:48:23 UTC  CROP  P01 P01_c01.jpg scan_box=347,49,440,98 size=700x369
2026-12-02 08:48:23 UTC  CROP  P02 P02_c01.jpg scan_box=557,88,1140,150 size=700x74
2026-12-02 08:48:23 UTC  CROP  P03 P03_c01.jpg scan_box=779,220,881,280 size=700x412
2026-12-02 08:48:23 UTC  CROP  P03 P03_c02.jpg scan_box=1042,219,1312,310 size=700x236
2026-12-02 08:48:24 UTC  CROP  P04 P04_c01.jpg scan_box=995,292,1190,351 size=700x212
2026-12-02 08:48:24 UTC  CROP  P05 P05_c01.jpg scan_box=695,381,1032,573 size=700x399
2026-12-02 08:48:24 UTC  CROP  P05 P05_c02.jpg scan_box=1096,391,1438,564 size=700x354
2026-12-02 08:48:24 UTC  CROP  P06 P06_c01.jpg scan_box=208,569,381,640 size=700x287
2026-12-02 08:48:24 UTC  CROP  P07 P07_c01.jpg scan_box=354,538,520,640 size=700x430
2026-12-02 08:48:24 UTC  CROP  P08 P08_c01.jpg scan_box=533,554,641,625 size=700x460
2026-12-02 08:48:24 UTC  CROP  P09 P09_c01.jpg scan_box=941,554,1302,647 size=700x180
2026-12-02 08:48:25 UTC  CROP  P10 P10_c01.jpg scan_box=209,635,343,692 size=700x298
2026-12-02 08:48:25 UTC  CROP  P11 P11_c01.jpg scan_box=620,694,1265,883 size=700x205
2026-12-02 08:48:25 UTC  CROP  P11 P11_c02.jpg scan_box=1222,756,1499,833 size=700x195
2026-12-02 08:48:25 UTC  CROP  P14 P14_c01.jpg scan_box=653,916,858,1015 size=700x338
2026-12-02 08:48:25 UTC  CROP  P16 P16_c01.jpg scan_box=600,982,664,1045 size=700x689
2026-12-02 08:48:25 UTC  CROP  P17 P17_c01.jpg scan_box=1188,947,1588,996 size=700x86
2026-12-02 08:48:26 UTC  CROP  P18 P18_c01.jpg scan_box=450,1031,854,1097 size=700x114
2026-12-02 08:48:26 UTC  CROP  P19 P19_c01.jpg scan_box=823,1010,1061,1076 size=700x194
2026-12-02 08:48:26 UTC  CROP  P21 P21_c01.jpg scan_box=54,1089,597,1161 size=700x93
2026-12-02 08:48:26 UTC  CROP  P22 P22_c01.jpg scan_box=686,1162,873,1232 size=700x262
2026-12-02 08:48:26 UTC  CROP  P23 P23_c01.jpg scan_box=835,1179,1527,1269 size=700x91
2026-12-02 08:48:58 UTC  CROP  P24 P24_c01.jpg scan_box=239,1242,598,1291 size=700x96
2026-12-02 08:48:58 UTC  CROP  P25 P25_c01.jpg scan_box=604,1298,989,1345 size=700x85
2026-12-02 08:48:58 UTC  CROP  P25 P25_c02.jpg scan_box=607,1342,1436,1415 size=700x62
2026-12-02 08:48:58 UTC  CROP  P26 P26_c01.jpg scan_box=1104,1404,1450,1485 size=700x164
2026-12-02 08:48:58 UTC  CROP  P27 P27_c01.jpg scan_box=231,1477,547,1559 size=700x182
2026-12-02 08:48:58 UTC  CROP  P28 P28_c01.jpg scan_box=989,1460,1142,1544 size=700x384
2026-12-02 08:48:58 UTC  CROP  P30 P30_c01.jpg scan_box=1078,1600,1322,1675 size=700x215
2026-12-02 08:48:59 UTC  CROP  P31 P31_c01.jpg scan_box=227,1682,439,1765 size=700x274
2026-12-02 08:48:59 UTC  CROP  P32 P32_c01.jpg scan_box=439,1679,726,1757 size=700x190
2026-12-02 08:48:59 UTC  CROP  P34 P34_c01.jpg scan_box=906,1761,1074,1860 size=700x413
2026-12-02 08:48:59 UTC  CROP  P34 P34_c02.jpg scan_box=1278,1755,1699,1899 size=700x239
2026-12-02 08:48:59 UTC  CROP  P35 P35_c01.jpg scan_box=589,1928,1322,2003 size=700x72
2026-12-02 08:48:59 UTC  CROP  P37 P37_c01.jpg scan_box=516,2050,610,2127 size=700x573
2026-12-02 08:48:59 UTC  CROP  P38 P38_c01.jpg scan_box=1031,2063,1125,2129 size=700x491
2026-12-02 08:49:00 UTC  CROP  P40 P40_c01.jpg scan_box=1264,2117,1559,2191 size=700x176
2026-12-02 08:49:00 UTC  CROP  P41 P41_c01.jpg scan_box=36,442,591,566 size=700x156 on=G02
2026-12-02 08:49:00 UTC  CROP  P42 P42_c01.jpg scan_box=1485,667,1715,973 size=526x700 on=G03
2026-12-02 08:49:00 UTC  CROP  P17 P17_c02.jpg scan_box=757,979,1043,1043 size=700x157
2026-12-02 08:49:00 UTC  CROP  P20 P20_c01.jpg scan_box=1071,1031,1353,1113 size=700x204 on=G04
2026-12-02 08:50:03 UTC  READINGS  places=35 letters=69 seen_sha256=679d83fe85b4ee27b0582eab6d3c1e1f26467c2d693956b4236d92353b1e0bbf
2026-12-02 08:51:18 UTC  CROP  P11 P11_c03.jpg scan_box=902,820,1008,880 size=700x396
2026-12-02 08:51:18 UTC  CROP  P41 P41_c02.jpg scan_box=101,501,567,567 size=700x99 on=G02
2026-12-02 08:51:18 UTC  CROP  P34 P34_c03.jpg scan_box=513,1786,809,1861 size=700x177
2026-12-02 08:51:18 UTC  CROP  X01 X01_c01.jpg scan_box=1261,1070,1339,1110 size=700x359 on=G04
2026-12-02 08:52:23 UTC  CROP  X02 X02_c01.jpg scan_box=362,539,513,606 size=700x311 on=G02
2026-12-02 08:55:10 UTC  APPLY  places=35 changed=10 page_sha256=83ac8299f1bca96380ee8f0feb4bfb04400d9f0c8d9b5e218a7b95610a5f2fcf answers_sha256=01897c6e927523673304179009fae55facaccfa9ef00b64b68ba9acb2c786a13 unknown_commands=0
2026-12-02 08:55:11 UTC  DONE  all conditions hold
2026-12-02 09:04:25 UTC  DONE  all conditions hold
```
