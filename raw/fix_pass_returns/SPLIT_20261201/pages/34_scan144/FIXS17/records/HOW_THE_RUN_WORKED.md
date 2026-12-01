# How the run worked: FIXS17_34_144

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS17_34_144

Page: cote 34, scan 144. Written by tools/done.py from out/progress.log, 2026-12-01 10:58:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 48 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

48 places listed.

| by choice | places |
|---|---|
| a letter | 37 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 6 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 31 |
| low | 5 |
| medium | 12 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:53:28 UTC  PLACES  places=48 pictures=5 his=0 placed_by_map=0
2026-12-01 10:54:12 UTC  CROP  P01 P01_c01.jpg scan_box=231,19,558,115 size=700x206
2026-12-01 10:54:12 UTC  CROP  P02 P02_c01.jpg scan_box=587,57,764,108 size=700x202
2026-12-01 10:54:12 UTC  CROP  P04 P04_c01.jpg scan_box=777,70,928,115 size=700x209
2026-12-01 10:54:13 UTC  CROP  P05 P05_c01.jpg scan_box=968,66,1026,111 size=700x543
2026-12-01 10:54:13 UTC  CROP  P06 P06_c01.jpg scan_box=425,130,492,195 size=700x679
2026-12-01 10:54:13 UTC  CROP  P07 P07_c01.jpg scan_box=305,137,357,201 size=569x700
2026-12-01 10:54:14 UTC  CROP  P08 P08_c01.jpg scan_box=402,224,959,320 size=700x121
2026-12-01 10:54:14 UTC  CROP  P08 P08_c02.jpg scan_box=985,216,1325,314 size=700x202
2026-12-01 10:54:14 UTC  CROP  P08 P08_c03.jpg scan_box=1376,216,1683,325 size=700x249
2026-12-01 10:54:15 UTC  CROP  P11 P11_c01.jpg scan_box=1114,367,1592,483 size=700x170
2026-12-01 10:54:15 UTC  CROP  P47 P47_c01.jpg scan_box=1317,22,1634,99 size=700x170
2026-12-01 10:54:15 UTC  CROP  P48 P48_c01.jpg scan_box=15,763,389,1187 size=617x700
2026-12-01 10:54:32 UTC  CROP  P14 P14_c01.jpg scan_box=747,547,1053,666 size=700x272
2026-12-01 10:54:33 UTC  CROP  P14 P14_c02.jpg scan_box=1196,549,1472,666 size=700x297
2026-12-01 10:54:33 UTC  CROP  P17 P17_c01.jpg scan_box=335,680,575,786 size=700x309
2026-12-01 10:54:34 UTC  CROP  P18 P18_c01.jpg scan_box=353,725,427,785 size=700x568
2026-12-01 10:54:34 UTC  CROP  P20 P20_c01.jpg scan_box=694,711,745,752 size=700x563
2026-12-01 10:54:35 UTC  CROP  P21 P21_c01.jpg scan_box=338,884,824,972 size=700x127
2026-12-01 10:54:35 UTC  CROP  P23 P23_c01.jpg scan_box=884,892,1607,985 size=700x90
2026-12-01 10:54:36 UTC  CROP  P24 P24_c01.jpg scan_box=742,951,1193,1092 size=700x219
2026-12-01 10:54:37 UTC  CROP  P24 P24_c02.jpg scan_box=1183,949,1628,1071 size=700x192
2026-12-01 10:54:38 UTC  CROP  P25 P25_c01.jpg scan_box=393,1135,1068,1295 size=700x166
2026-12-01 10:54:38 UTC  CROP  P26 P26_c01.jpg scan_box=351,1313,546,1375 size=700x223
2026-12-01 10:54:38 UTC  CROP  P31 P31_c01.jpg scan_box=1401,1371,1462,1441 size=610x700
2026-12-01 10:54:38 UTC  CROP  P32 P32_c01.jpg scan_box=368,1472,1393,1577 size=700x72
2026-12-01 10:54:39 UTC  CROP  P33 P33_c01.jpg scan_box=701,1599,1035,1666 size=700x140
2026-12-01 10:54:40 UTC  CROP  P36 P36_c01.jpg scan_box=738,1824,1012,1896 size=700x184
2026-12-01 10:54:41 UTC  CROP  P40 P40_c01.jpg scan_box=1495,1871,1655,1939 size=700x298
2026-12-01 10:54:41 UTC  CROP  P43 P43_c01.jpg scan_box=893,2011,1019,2091 size=700x444
2026-12-01 10:54:42 UTC  CROP  P48 P48_c02.jpg scan_box=15,908,443,1256 size=700x569
2026-12-01 10:55:41 UTC  READINGS  places=48 letters=75 seen_sha256=6afadc4d4c24c31999808b9c5db7b1cfa0a0559b8cffe57763b9b27d1c955b80
2026-12-01 10:56:22 UTC  CROP  P07 P07_c02.jpg scan_box=1132,129,1194,180 size=700x576
2026-12-01 10:56:23 UTC  CROP  P08 P08_c04.jpg scan_box=1365,224,1670,322 size=700x225
2026-12-01 10:56:23 UTC  CROP  P11 P11_c02.jpg scan_box=1117,364,1452,481 size=700x244
2026-12-01 10:56:23 UTC  CROP  P11 P11_c03.jpg scan_box=1407,361,1664,478 size=700x319
2026-12-01 10:56:24 UTC  CROP  P32 P32_c02.jpg scan_box=368,1457,802,1572 size=700x185
2026-12-01 10:56:24 UTC  CROP  P33 P33_c02.jpg scan_box=738,1450,1078,1571 size=700x249
2026-12-01 10:56:24 UTC  CROP  P33 P33_c03.jpg scan_box=1107,1435,1394,1556 size=700x295
2026-12-01 10:56:24 UTC  CROP  P44 P44_c01.jpg scan_box=1192,2045,1449,2118 size=700x199
2026-12-01 10:56:25 UTC  CROP  P48 P48_c03.jpg scan_box=141,984,439,1222 size=700x559
2026-12-01 10:56:25 UTC  CROP  P05 P05_c02.jpg scan_box=1525,76,1662,126 size=700x255
2026-12-01 10:58:27 UTC  APPLY  places=48 changed=11 page_sha256=ae50454f9e8f0443def0fc3df0a77ceb1ecfd14e9e2fde82d9dbf9ec2a8c48dd answers_sha256=87995b852101f68c5ce51f103d3c3e25aec40f1f6225711fc211d62a39236db2 unknown_commands=0
2026-12-01 10:58:58 UTC  DONE  all conditions hold
```
