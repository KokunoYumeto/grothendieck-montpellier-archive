# How the run worked: Q161x4_02_161-4_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_02_161-4_010

Page: cote 161-4, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 09:15:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:30:36 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=38
2026-12-02 08:32:00 UTC  CROP  P02 P02_c01.jpg scan_box=1123,171,1279,235 size=700x287
2026-12-02 08:32:00 UTC  CROP  P02 P02_c02.jpg scan_box=1361,166,1467,226 size=700x396
2026-12-02 08:32:01 UTC  CROP  P05 P05_c01.jpg scan_box=609,396,807,448 size=700x184
2026-12-02 08:32:01 UTC  CROP  P06 P06_c01.jpg scan_box=861,378,1006,453 size=700x362
2026-12-02 08:32:01 UTC  CROP  P09 P09_c01.jpg scan_box=203,535,363,607 size=700x315
2026-12-02 08:32:01 UTC  CROP  P11 P11_c01.jpg scan_box=1374,604,1556,679 size=700x288
2026-12-02 08:32:01 UTC  CROP  P13 P13_c01.jpg scan_box=281,777,451,831 size=700x222
2026-12-02 08:32:01 UTC  CROP  P14 P14_c01.jpg scan_box=716,760,852,816 size=700x288
2026-12-02 08:32:01 UTC  CROP  P16 P16_c01.jpg scan_box=965,807,1109,901 size=700x457
2026-12-02 08:32:02 UTC  CROP  P17 P17_c01.jpg scan_box=1114,803,1176,886 size=523x700
2026-12-02 08:32:02 UTC  CROP  P20 P20_c01.jpg scan_box=684,940,1036,1020 size=700x159
2026-12-02 08:32:02 UTC  CROP  P21 P21_c01.jpg scan_box=672,996,871,1058 size=700x218
2026-12-02 08:32:02 UTC  CROP  P23 P23_c01.jpg scan_box=1433,1072,1521,1124 size=700x414
2026-12-02 08:32:02 UTC  CROP  P25 P25_c01.jpg scan_box=1419,1104,1690,1204 size=700x258
2026-12-02 08:32:02 UTC  CROP  P29 P29_c01.jpg scan_box=525,1375,622,1420 size=700x325
2026-12-02 08:32:02 UTC  CROP  P30 P30_c01.jpg scan_box=1005,1370,1089,1428 size=700x483
2026-12-02 08:32:03 UTC  CROP  P31 P31_c01.jpg scan_box=217,1460,560,1525 size=700x133
2026-12-02 08:32:03 UTC  CROP  P33 P33_c01.jpg scan_box=255,1693,366,1794 size=700x637
2026-12-02 08:32:04 UTC  CROP  P34 P34_c01.jpg scan_box=376,1650,543,1790 size=700x587
2026-12-02 08:32:04 UTC  CROP  P35 P35_c01.jpg scan_box=569,1672,736,1785 size=700x474
2026-12-02 08:32:04 UTC  CROP  P36 P36_c01.jpg scan_box=674,1778,833,1841 size=700x277
2026-12-02 08:32:04 UTC  CROP  P37 P37_c01.jpg scan_box=1327,1715,1436,1779 size=700x411
2026-12-02 08:32:04 UTC  CROP  P37 P37_c02.jpg scan_box=1499,1768,1698,1837 size=700x243
2026-12-02 08:32:05 UTC  CROP  P38 P38_c01.jpg scan_box=838,1876,891,1922 size=700x608
2026-12-02 08:33:39 UTC  READINGS  places=23 letters=45 seen_sha256=80ff8dd4cd2e9711af9d6d97597cb665cf17b324b66bf07665e83f8a85ed529a
2026-12-02 08:36:16 UTC  CROP  P37 P37_c03.jpg scan_box=876,1649,1328,1806 size=700x243
2026-12-02 08:36:16 UTC  CROP  X01 X01_c01.jpg scan_box=394,1712,538,1794 size=700x399 on=G05
2026-12-02 08:36:16 UTC  CROP  X02 X02_c01.jpg scan_box=547,1708,734,1792 size=700x314 on=G05
2026-12-02 08:38:59 UTC  APPLY  places=23 changed=7 page_sha256=48b59b48f04e1886777ead3d96f34fee0c233049a2a46c8909a6509846eae5e7 answers_sha256=7314619a0d5d28bd63ae8ebe17d43a7dca945471cbe0ac4bff08b00e7df13705 unknown_commands=0
2026-12-02 08:38:59 UTC  DONE  all conditions hold
2026-12-02 09:15:51 UTC  DONE  all conditions hold
```
