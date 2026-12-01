# How the run worked: FIXA76_77_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA76_77_020

Page: cote 77, scan 20. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 2 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 15:19:21 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=16
2026-12-01 15:20:02 UTC  CROP  P01 P01_c01.jpg scan_box=295,57,823,172 size=700x152
2026-12-01 15:20:02 UTC  CROP  P01 P01_c02.jpg scan_box=804,63,1401,169 size=700x124
2026-12-01 15:20:02 UTC  CROP  P02 P02_c01.jpg scan_box=291,165,676,256 size=700x165
2026-12-01 15:20:02 UTC  CROP  P03 P03_c01.jpg scan_box=1201,168,1319,296 size=645x700
2026-12-01 15:20:02 UTC  CROP  P05 P05_c01.jpg scan_box=471,361,694,458 size=700x304
2026-12-01 15:20:02 UTC  CROP  P06 P06_c01.jpg scan_box=442,465,766,547 size=700x177
2026-12-01 15:20:02 UTC  CROP  P07 P07_c01.jpg scan_box=429,609,831,787 size=700x310
2026-12-01 15:20:02 UTC  CROP  P07 P07_c02.jpg scan_box=830,614,1168,702 size=700x182
2026-12-01 15:20:02 UTC  CROP  P07 P07_c03.jpg scan_box=924,694,1297,788 size=700x176
2026-12-01 15:20:03 UTC  CROP  P07 P07_c04.jpg scan_box=928,785,1292,867 size=700x158
2026-12-01 15:20:03 UTC  CROP  P08 P08_c01.jpg scan_box=777,898,1037,999 size=700x272
2026-12-01 15:20:03 UTC  CROP  P09 P09_c01.jpg scan_box=1261,904,1420,989 size=700x374
2026-12-01 15:20:03 UTC  CROP  P10 P10_c01.jpg scan_box=1515,1000,1663,1094 size=700x445 on=G03
2026-12-01 15:20:03 UTC  CROP  P11 P11_c01.jpg scan_box=365,1252,492,1380 size=695x700
2026-12-01 15:20:03 UTC  CROP  P11 P11_c02.jpg scan_box=844,1220,1069,1330 size=700x342
2026-12-01 15:20:04 UTC  CROP  P11 P11_c03.jpg scan_box=1015,1346,1171,1462 size=700x521
2026-12-01 15:20:04 UTC  CROP  P12 P12_c01.jpg scan_box=658,1501,1035,1651 size=700x279
2026-12-01 15:20:04 UTC  CROP  P13 P13_c01.jpg scan_box=1150,1550,1643,1699 size=700x212
2026-12-01 15:20:04 UTC  CROP  P15 P15_c01.jpg scan_box=1081,1676,1228,1772 size=700x457
2026-12-01 15:20:05 UTC  CROP  P16 P16_c01.jpg scan_box=1356,1674,1651,1792 size=700x280
2026-12-01 15:20:05 UTC  CROP  P18 P18_c01.jpg scan_box=988,1743,1170,1855 size=700x431
2026-12-01 15:20:05 UTC  CROP  P19 P19_c01.jpg scan_box=1186,1964,1433,2143 size=700x507
2026-12-01 15:20:05 UTC  CROP  P19 P19_c02.jpg scan_box=1450,1975,1641,2154 size=700x656
2026-12-01 15:20:05 UTC  CROP  P20 P20_c01.jpg scan_box=332,2163,536,2224 size=700x209
2026-12-01 15:20:06 UTC  CROP  P21 P21_c01.jpg scan_box=138,1961,208,2193 size=211x700
2026-12-01 15:20:06 UTC  CROP  P22 P22_c01.jpg scan_box=115,2006,208,2085 size=700x595
2026-12-01 15:20:06 UTC  CROP  P23 P23_c01.jpg scan_box=107,1943,208,2029 size=700x596
2026-12-01 15:20:06 UTC  CROP  P25 P25_c01.jpg scan_box=107,1937,205,2026 size=700x636
2026-12-01 15:20:06 UTC  CROP  P26 P26_c01.jpg scan_box=276,2067,421,2143 size=700x367
2026-12-01 15:20:06 UTC  CROP  P27 P27_c01.jpg scan_box=434,2105,680,2181 size=700x216
2026-12-01 15:20:30 UTC  CROP  P07 P07_c05.jpg scan_box=660,680,830,783 size=700x424
2026-12-01 15:20:30 UTC  CROP  P07 P07_c06.jpg scan_box=965,607,1078,697 size=700x558
2026-12-01 15:20:30 UTC  CROP  P09 P09_c02.jpg scan_box=1259,897,1431,984 size=700x354
2026-12-01 15:20:30 UTC  CROP  P10 P10_c02.jpg scan_box=1467,997,1670,1094 size=700x334 on=G02
2026-12-01 15:20:30 UTC  CROP  P10 P10_c03.jpg scan_box=310,1090,688,1182 size=700x170 on=G02
2026-12-01 15:20:30 UTC  CROP  P12 P12_c02.jpg scan_box=801,1505,903,1653 size=482x700
2026-12-01 15:20:31 UTC  CROP  P18 P18_c02.jpg scan_box=1603,1138,1671,1263 size=381x700 on=G03
2026-12-01 15:20:31 UTC  CROP  P19 P19_c03.jpg scan_box=1168,2055,1400,2159 size=700x314
2026-12-01 15:20:31 UTC  CROP  P24 P24_c01.jpg scan_box=107,1943,398,2219 size=700x664
2026-12-01 15:20:31 UTC  CROP  P05 P05_c02.jpg scan_box=415,363,669,453 size=700x248
2026-12-01 15:21:07 UTC  READINGS  places=24 letters=41 seen_sha256=383737bde743056d39916d1cb58506552325313f5295df14771dc56deb223b79
2026-12-01 15:21:24 UTC  CROP  P13 P13_c02.jpg scan_box=1087,1561,1650,1693 size=700x164 on=G03
2026-12-01 15:21:24 UTC  CROP  P16 P16_c02.jpg scan_box=1544,1676,1663,1784 size=700x635
2026-12-01 15:21:24 UTC  CROP  P18 P18_c03.jpg scan_box=336,1872,972,1989 size=700x129
2026-12-01 15:21:24 UTC  CROP  P10 P10_c04.jpg scan_box=1441,998,1661,1092 size=700x299 on=G02
2026-12-01 15:21:24 UTC  CROP  P01 P01_c03.jpg scan_box=1270,66,1458,173 size=700x398
2026-12-01 15:23:00 UTC  APPLY  places=24 changed=8 page_sha256=87fecdba6b43e757f1eccc230c1bb6b5af7aa97311fdf2b28775fcecbef94f25 answers_sha256=e81ec40b1a8be307330acf713534c2a506233dec199d20d373810fffe22654b3 unknown_commands=0
2026-12-01 15:23:02 UTC  DONE  all conditions hold
2026-12-01 15:45:03 UTC  DONE  all conditions hold
```
