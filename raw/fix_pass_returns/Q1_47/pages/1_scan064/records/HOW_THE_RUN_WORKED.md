# How the run worked: Q1_47_1_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_47_1_064

Page: cote 1, scan 64. Written by tools/done.py from out/progress.log, 2026-12-02 09:00:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 22 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:25:43 UTC  PLACES  places=32 pictures=5 his=0 placed_by_map=41
2026-12-02 08:27:41 UTC  CROP  P01 P01_c01.jpg scan_box=713,53,807,117 size=700x477
2026-12-02 08:27:42 UTC  CROP  P02 P02_c01.jpg scan_box=933,56,1191,127 size=700x193
2026-12-02 08:27:42 UTC  CROP  P03 P03_c01.jpg scan_box=454,117,641,177 size=700x225
2026-12-02 08:27:42 UTC  CROP  P04 P04_c01.jpg scan_box=838,188,1251,261 size=700x124
2026-12-02 08:27:42 UTC  CROP  P06 P06_c01.jpg scan_box=967,281,1300,345 size=700x135
2026-12-02 08:27:42 UTC  CROP  P07 P07_c01.jpg scan_box=1326,258,1581,351 size=700x255
2026-12-02 08:27:42 UTC  CROP  P08 P08_c01.jpg scan_box=456,333,738,410 size=700x191
2026-12-02 08:27:42 UTC  CROP  P09 P09_c01.jpg scan_box=1205,350,1325,414 size=700x373
2026-12-02 08:27:43 UTC  CROP  P13 P13_c01.jpg scan_box=745,535,1048,592 size=700x132
2026-12-02 08:27:43 UTC  CROP  P14 P14_c01.jpg scan_box=1291,535,1513,594 size=700x186
2026-12-02 08:27:43 UTC  CROP  P16 P16_c01.jpg scan_box=862,826,1051,897 size=700x263
2026-12-02 08:27:43 UTC  CROP  P16 P16_c02.jpg scan_box=1188,829,1361,909 size=700x324
2026-12-02 08:27:43 UTC  CROP  P18 P18_c01.jpg scan_box=997,921,1166,979 size=700x240
2026-12-02 08:27:43 UTC  CROP  P19 P19_c01.jpg scan_box=347,993,445,1071 size=700x557
2026-12-02 08:27:44 UTC  CROP  P20 P20_c01.jpg scan_box=594,982,729,1067 size=700x441
2026-12-02 08:27:44 UTC  CROP  P22 P22_c01.jpg scan_box=346,1072,478,1169 size=700x514
2026-12-02 08:27:44 UTC  CROP  P23 P23_c01.jpg scan_box=463,1083,723,1177 size=700x253
2026-12-02 08:27:44 UTC  CROP  P24 P24_c01.jpg scan_box=723,1082,846,1170 size=700x501
2026-12-02 08:27:44 UTC  CROP  P25 P25_c01.jpg scan_box=1150,1075,1306,1174 size=700x444
2026-12-02 08:27:44 UTC  CROP  P26 P26_c01.jpg scan_box=1445,1099,1528,1170 size=700x599
2026-12-02 08:27:44 UTC  CROP  P28 P28_c01.jpg scan_box=1472,1185,1642,1256 size=700x292
2026-12-02 08:27:45 UTC  CROP  P29 P29_c01.jpg scan_box=965,1268,1194,1336 size=700x208
2026-12-02 08:27:45 UTC  CROP  P30 P30_c01.jpg scan_box=756,1330,862,1405 size=700x495
2026-12-02 08:27:45 UTC  CROP  P31 P31_c01.jpg scan_box=688,1417,853,1502 size=700x361
2026-12-02 08:27:45 UTC  CROP  P31 P31_c02.jpg scan_box=1063,1424,1237,1526 size=700x410
2026-12-02 08:27:45 UTC  CROP  P32 P32_c01.jpg scan_box=601,1628,1009,1708 size=700x137
2026-12-02 08:27:45 UTC  CROP  P34 P34_c01.jpg scan_box=1298,1794,1427,1873 size=700x429
2026-12-02 08:27:45 UTC  CROP  P35 P35_c01.jpg scan_box=413,1863,541,1942 size=700x432
2026-12-02 08:27:45 UTC  CROP  P36 P36_c01.jpg scan_box=565,1862,1072,1949 size=700x120
2026-12-02 08:27:46 UTC  CROP  P37 P37_c01.jpg scan_box=1154,1978,1416,2036 size=700x155
2026-12-02 08:27:46 UTC  CROP  P38 P38_c01.jpg scan_box=420,2048,625,2110 size=700x212
2026-12-02 08:27:46 UTC  CROP  P40 P40_c01.jpg scan_box=834,2020,1333,2089 size=700x97
2026-12-02 08:27:46 UTC  CROP  P41 P41_c01.jpg scan_box=1328,2050,1448,2110 size=700x350
2026-12-02 08:28:54 UTC  CROP  P05 P05_c01.jpg scan_box=1345,194,1595,276 size=700x230
2026-12-02 08:28:54 UTC  CROP  P41 P41_c02.jpg scan_box=1353,2044,1634,2119 size=700x187
2026-12-02 08:28:54 UTC  CROP  P32 P32_c02.jpg scan_box=418,1614,490,1677 size=700x612
2026-12-02 08:29:41 UTC  READINGS  places=32 letters=64 seen_sha256=1c2dd288df161db6792f1a9f6ca5befa55c9386ed2a9fa0be4bceb415184c2db
2026-12-02 08:33:18 UTC  APPLY  places=32 changed=11 page_sha256=f19aea4a9f783eb56c0f30e7a2df206e91f0dfa6311228d8a7b7545a25c4142c answers_sha256=8930031cc818b7a78df39516767a8924a85f91a71a3ab757664267b03b5d081e unknown_commands=0
2026-12-02 08:33:18 UTC  DONE  all conditions hold
2026-12-02 08:44:36 UTC  APPLY  places=32 changed=11 page_sha256=a5b2e62e95dffaf838d865990c4471288e128468ba08c88209564e6750a0eebd answers_sha256=1046c7bac0af1308d3d313bc36a65078a3f0c0660940be73835cad7fbfcc27f0 unknown_commands=0
2026-12-02 08:44:36 UTC  DONE  all conditions hold
2026-12-02 09:00:51 UTC  DONE  all conditions hold
```
