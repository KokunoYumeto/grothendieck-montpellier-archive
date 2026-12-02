# How the run worked: Q106_01_106_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q106_01_106_008

Page: cote 106, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |

Changed without a close-up: X04 (none (G03 x0.62)).

## The log

```
2026-12-02 08:44:29 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=31
2026-12-02 08:45:48 UTC  CROP  P01 P01_c01.jpg scan_box=953,265,1284,351 size=700x182
2026-12-02 08:45:48 UTC  CROP  P02 P02_c01.jpg scan_box=945,371,1198,519 size=700x409
2026-12-02 08:45:48 UTC  CROP  P04 P04_c01.jpg scan_box=256,514,340,616 size=576x700
2026-12-02 08:45:49 UTC  CROP  P05 P05_c01.jpg scan_box=1101,525,1280,636 size=700x434
2026-12-02 08:45:49 UTC  CROP  P06 P06_c01.jpg scan_box=682,660,1089,785 size=700x215
2026-12-02 08:45:49 UTC  CROP  P06 P06_c02.jpg scan_box=1243,647,1538,752 size=700x249
2026-12-02 08:45:49 UTC  CROP  P07 P07_c01.jpg scan_box=258,806,750,918 size=700x159
2026-12-02 08:45:49 UTC  CROP  P08 P08_c01.jpg scan_box=966,828,1222,937 size=700x298
2026-12-02 08:45:49 UTC  CROP  P09 P09_c01.jpg scan_box=255,974,740,1068 size=700x136
2026-12-02 08:45:50 UTC  CROP  P10 P10_c01.jpg scan_box=666,1076,980,1184 size=700x241
2026-12-02 08:45:50 UTC  CROP  P10 P10_c02.jpg scan_box=984,1079,1332,1182 size=700x207
2026-12-02 08:45:50 UTC  CROP  P13 P13_c01.jpg scan_box=1347,1303,1580,1406 size=700x309
2026-12-02 08:45:50 UTC  CROP  P14 P14_c01.jpg scan_box=277,1421,596,1512 size=700x200
2026-12-02 08:45:50 UTC  CROP  P16 P16_c01.jpg scan_box=1108,1498,1245,1609 size=700x567
2026-12-02 08:45:51 UTC  CROP  P18 P18_c01.jpg scan_box=1213,1764,1494,1868 size=700x259
2026-12-02 08:45:51 UTC  CROP  P19 P19_c01.jpg scan_box=1828,1725,2132,1867 size=700x327
2026-12-02 08:45:51 UTC  CROP  P20 P20_c01.jpg scan_box=844,1860,1198,1966 size=700x210
2026-12-02 08:45:51 UTC  CROP  P21 P21_c01.jpg scan_box=1213,1874,2046,1966 size=700x77
2026-12-02 08:45:52 UTC  CROP  P22 P22_c01.jpg scan_box=673,1952,925,2082 size=700x361
2026-12-02 08:45:52 UTC  CROP  P23 P23_c01.jpg scan_box=1218,1973,1342,2055 size=700x463
2026-12-02 08:45:52 UTC  CROP  P24 P24_c01.jpg scan_box=501,2067,943,2209 size=700x225
2026-12-02 08:45:52 UTC  CROP  P25 P25_c01.jpg scan_box=1353,2038,1780,2149 size=700x182
2026-12-02 08:45:52 UTC  CROP  P26 P26_c01.jpg scan_box=1890,1960,2114,2094 size=700x419
2026-12-02 08:45:53 UTC  CROP  P27 P27_c01.jpg scan_box=604,2386,1107,2542 size=700x217
2026-12-02 08:45:53 UTC  CROP  P28 P28_c01.jpg scan_box=1222,2393,2113,2484 size=700x71
2026-12-02 08:45:53 UTC  CROP  P29 P29_c01.jpg scan_box=1549,2476,1889,2559 size=700x171
2026-12-02 08:45:53 UTC  CROP  P31 P31_c01.jpg scan_box=218,2574,537,2797 size=700x489
2026-12-02 08:45:53 UTC  CROP  P31 P31_c02.jpg scan_box=530,2544,807,2832 size=673x700
2026-12-02 08:47:02 UTC  CROP  P21 P21_c02.jpg scan_box=1212,1863,1697,1967 size=700x150 on=G03
2026-12-02 08:47:02 UTC  CROP  P28 P28_c02.jpg scan_box=1930,2389,2042,2479 size=700x562 on=G04
2026-12-02 08:47:49 UTC  READINGS  places=25 letters=50 seen_sha256=bdb9f08ab308b9d987246ed428317c456cc128361adf564a359a43f898ae3475
2026-12-02 08:49:58 UTC  CROP  X01 X01_c01.jpg scan_box=1130,268,1290,342 size=700x324 on=G01
2026-12-02 08:49:58 UTC  CROP  X02 X02_c01.jpg scan_box=273,1902,366,1972 size=700x527 on=G03
2026-12-02 08:51:54 UTC  APPLY  places=25 changed=19 page_sha256=b3a873c5b8cb398c22c18374bb4bc8e0b0933035dd61cb35dedacc69a49cc09a answers_sha256=a85231ba12ad4a065353f8519e2f000a70e98da9e880cf4e72223de9e7951943 unknown_commands=0
2026-12-02 08:51:54 UTC  DONE  all conditions hold
2026-12-02 09:03:25 UTC  DONE  all conditions hold
```
