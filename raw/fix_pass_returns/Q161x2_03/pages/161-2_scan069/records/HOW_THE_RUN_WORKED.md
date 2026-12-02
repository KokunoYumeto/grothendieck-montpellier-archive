# How the run worked: Q161x2_03_161-2_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_03_161-2_069

Page: cote 161-2, scan 69. Written by tools/done.py from out/progress.log, 2026-12-02 08:50:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:32:29 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=37
2026-12-02 08:34:01 UTC  CROP  P01 P01_c01.jpg scan_box=627,177,715,255 size=700x620
2026-12-02 08:34:01 UTC  CROP  P03 P03_c01.jpg scan_box=900,251,980,302 size=700x446
2026-12-02 08:34:01 UTC  CROP  P05 P05_c01.jpg scan_box=1333,235,1524,311 size=700x279
2026-12-02 08:34:01 UTC  CROP  P06 P06_c01.jpg scan_box=878,290,1201,365 size=700x163
2026-12-02 08:34:01 UTC  CROP  P07 P07_c01.jpg scan_box=1276,300,1528,370 size=700x194
2026-12-02 08:34:02 UTC  CROP  P08 P08_c01.jpg scan_box=519,370,762,447 size=700x222
2026-12-02 08:34:02 UTC  CROP  P08 P08_c02.jpg scan_box=926,361,1090,432 size=700x303
2026-12-02 08:34:02 UTC  CROP  P10 P10_c01.jpg scan_box=837,442,972,507 size=700x337
2026-12-02 08:34:02 UTC  CROP  P11 P11_c01.jpg scan_box=1124,451,1298,501 size=700x201
2026-12-02 08:34:02 UTC  CROP  P13 P13_c01.jpg scan_box=691,573,957,659 size=700x226
2026-12-02 08:34:02 UTC  CROP  P15 P15_c01.jpg scan_box=1486,652,1597,726 size=700x467
2026-12-02 08:34:03 UTC  CROP  P16 P16_c01.jpg scan_box=203,799,305,855 size=700x384
2026-12-02 08:34:03 UTC  CROP  P17 P17_c01.jpg scan_box=420,801,513,850 size=700x369
2026-12-02 08:34:03 UTC  CROP  P18 P18_c01.jpg scan_box=629,777,1051,857 size=700x133
2026-12-02 08:34:03 UTC  CROP  P20 P20_c01.jpg scan_box=566,844,870,912 size=700x157
2026-12-02 08:34:03 UTC  CROP  P21 P21_c01.jpg scan_box=428,924,626,990 size=700x233
2026-12-02 08:34:03 UTC  CROP  P23 P23_c01.jpg scan_box=1077,1001,1196,1055 size=700x318
2026-12-02 08:34:03 UTC  CROP  P25 P25_c01.jpg scan_box=1073,1069,1183,1121 size=700x331
2026-12-02 08:34:04 UTC  CROP  P26 P26_c01.jpg scan_box=1305,1047,1678,1129 size=700x154
2026-12-02 08:34:04 UTC  CROP  P27 P27_c01.jpg scan_box=242,1134,425,1198 size=700x245
2026-12-02 08:34:04 UTC  CROP  P29 P29_c01.jpg scan_box=703,1123,977,1199 size=700x194
2026-12-02 08:34:04 UTC  CROP  P30 P30_c01.jpg scan_box=939,1100,1231,1189 size=700x213
2026-12-02 08:34:04 UTC  CROP  P32 P32_c01.jpg scan_box=862,1206,1177,1270 size=700x142
2026-12-02 08:34:04 UTC  CROP  P35 P35_c01.jpg scan_box=1289,1305,1587,1421 size=700x272
2026-12-02 08:34:05 UTC  CROP  P36 P36_c01.jpg scan_box=292,1754,669,1836 size=700x152
2026-12-02 08:34:05 UTC  CROP  P36 P36_c02.jpg scan_box=676,1752,1040,1834 size=700x158
2026-12-02 08:34:05 UTC  CROP  P37 P37_c01.jpg scan_box=235,1892,1014,1962 size=700x63
2026-12-02 08:34:05 UTC  CROP  P38 P38_c01.jpg scan_box=0,1028,228,1276 size=644x700 on=page.jpg
2026-12-02 08:35:41 UTC  READINGS  places=27 letters=52 seen_sha256=5e9e064ff07be8b58fb5209ba2e8ffde916ebd63a485f49576fb4a5fd8a7dae4
2026-12-02 08:37:37 UTC  CROP  P18 P18_c02.jpg scan_box=853,784,965,852 size=700x425
2026-12-02 08:37:37 UTC  CROP  P36 P36_c03.jpg scan_box=988,1745,1117,1802 size=700x309
2026-12-02 08:37:37 UTC  CROP  P37 P37_c02.jpg scan_box=234,1895,471,1971 size=700x224
2026-12-02 08:37:37 UTC  CROP  P38 P38_c02.jpg scan_box=74,1127,189,1216 size=700x542 on=G04
2026-12-02 08:39:28 UTC  APPLY  places=27 changed=9 page_sha256=da190a4b8465fae14cab50efcee2ba38f42c9d5b93d683d0e1f3de3aa45777cf answers_sha256=26f135ac4ea6f70ed82b9bc3f47330a6652316045410562af78d365d400b134d unknown_commands=0
2026-12-02 08:39:28 UTC  DONE  all conditions hold
2026-12-02 08:50:16 UTC  DONE  all conditions hold
```
