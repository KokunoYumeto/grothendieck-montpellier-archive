# How the run worked: FIXA75_77_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA75_77_008

Page: cote 77, scan 8. Written by tools/done.py from out/progress.log, 2026-12-01 15:48:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:18:05 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=22
2026-12-01 15:18:25 UTC  CROP  P02 P02_c01.jpg scan_box=861,139,1141,208 size=700x172
2026-12-01 15:18:25 UTC  CROP  P05 P05_c01.jpg scan_box=480,275,710,372 size=700x295
2026-12-01 15:18:25 UTC  CROP  P06 P06_c01.jpg scan_box=799,279,1227,373 size=700x154
2026-12-01 15:18:25 UTC  CROP  P07 P07_c01.jpg scan_box=301,480,645,552 size=700x147
2026-12-01 15:18:25 UTC  CROP  P07 P07_c02.jpg scan_box=747,467,1192,551 size=700x132
2026-12-01 15:18:25 UTC  CROP  P07 P07_c03.jpg scan_box=308,535,705,618 size=700x146
2026-12-01 15:18:25 UTC  CROP  P08 P08_c01.jpg scan_box=724,622,1167,707 size=700x134
2026-12-01 15:18:25 UTC  CROP  P09 P09_c01.jpg scan_box=699,696,841,806 size=700x542
2026-12-01 15:18:25 UTC  CROP  P10 P10_c01.jpg scan_box=976,700,1093,805 size=700x628
2026-12-01 15:18:25 UTC  CROP  P11 P11_c01.jpg scan_box=1104,690,1310,800 size=700x374
2026-12-01 15:18:25 UTC  CROP  P12 P12_c01.jpg scan_box=254,890,539,1012 size=700x300
2026-12-01 15:18:25 UTC  CROP  P12 P12_c02.jpg scan_box=527,892,888,995 size=700x200
2026-12-01 15:18:25 UTC  CROP  P12 P12_c03.jpg scan_box=890,890,1195,995 size=700x241
2026-12-01 15:18:25 UTC  CROP  P12 P12_c04.jpg scan_box=1147,881,1527,992 size=700x204
2026-12-01 15:18:25 UTC  CROP  P13 P13_c01.jpg scan_box=528,1085,803,1175 size=700x229
2026-12-01 15:18:26 UTC  CROP  P13 P13_c02.jpg scan_box=790,1089,1018,1178 size=700x273
2026-12-01 15:18:26 UTC  CROP  P13 P13_c03.jpg scan_box=1048,1073,1246,1178 size=700x371
2026-12-01 15:18:26 UTC  CROP  P14 P14_c01.jpg scan_box=735,1206,927,1334 size=700x467
2026-12-01 15:18:26 UTC  CROP  P15 P15_c01.jpg scan_box=1212,1211,1537,1331 size=700x258
2026-12-01 15:18:26 UTC  CROP  P16 P16_c01.jpg scan_box=510,1448,825,1528 size=700x178
2026-12-01 15:18:26 UTC  CROP  P17 P17_c01.jpg scan_box=357,1582,525,1669 size=700x362
2026-12-01 15:18:26 UTC  CROP  P17 P17_c02.jpg scan_box=719,1481,1101,1567 size=700x158
2026-12-01 15:18:26 UTC  CROP  P19 P19_c01.jpg scan_box=646,1762,932,1856 size=700x230
2026-12-01 15:18:26 UTC  CROP  P19 P19_c02.jpg scan_box=944,1757,1325,1857 size=700x184
2026-12-01 15:18:26 UTC  CROP  P21 P21_c01.jpg scan_box=1337,1836,1658,1946 size=700x240
2026-12-01 15:18:26 UTC  CROP  P22 P22_c01.jpg scan_box=756,2056,836,2138 size=683x700
2026-12-01 15:18:26 UTC  CROP  P23 P23_c01.jpg scan_box=925,2048,1002,2139 size=592x700
2026-12-01 15:18:26 UTC  CROP  P24 P24_c01.jpg scan_box=1197,2032,1305,2128 size=700x622
2026-12-01 15:18:26 UTC  CROP  P25 P25_c01.jpg scan_box=1379,2030,1508,2135 size=700x570
2026-12-01 15:18:26 UTC  CROP  P26 P26_c01.jpg scan_box=283,2165,476,2253 size=700x319
2026-12-01 15:18:26 UTC  CROP  P27 P27_c01.jpg scan_box=571,2161,786,2247 size=700x280
2026-12-01 15:18:26 UTC  CROP  P28 P28_c01.jpg scan_box=465,2245,822,2342 size=700x190
2026-12-01 15:19:08 UTC  READINGS  places=23 letters=30 seen_sha256=7957b71f01827d2d33a6d021f735f42e863c2be417a5cdc47e5c9a74511398a6
2026-12-01 15:19:29 UTC  CROP  P06 P06_c02.jpg scan_box=1060,283,1211,363 size=700x371
2026-12-01 15:19:29 UTC  CROP  P10 P10_c02.jpg scan_box=930,704,1081,796 size=700x426
2026-12-01 15:19:30 UTC  CROP  P12 P12_c05.jpg scan_box=1298,892,1514,983 size=700x295
2026-12-01 15:19:30 UTC  CROP  P12 P12_c06.jpg scan_box=1085,892,1290,982 size=700x307
2026-12-01 15:19:30 UTC  CROP  P13 P13_c04.jpg scan_box=539,1079,753,1184 size=700x343
2026-12-01 15:19:30 UTC  CROP  P13 P13_c05.jpg scan_box=1065,1080,1236,1178 size=700x401
2026-12-01 15:19:30 UTC  CROP  P14 P14_c02.jpg scan_box=821,1205,892,1290 size=585x700
2026-12-01 15:19:30 UTC  CROP  P17 P17_c03.jpg scan_box=833,1500,960,1554 size=700x298
2026-12-01 15:20:45 UTC  APPLY  places=23 changed=6 page_sha256=60f9299357998eea36abe4b93b12a8b65ce254410088e3083a1550b208ea541a answers_sha256=c2af14f1643613d0f793f467b7b60997896186b40d805f52c023b11092043bf1 unknown_commands=0
2026-12-01 15:20:46 UTC  DONE  all conditions hold
2026-12-01 15:48:20 UTC  DONE  all conditions hold
```
