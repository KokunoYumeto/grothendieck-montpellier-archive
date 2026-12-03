# How the run worked: Q29_03_29_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_03_29_048

Page: cote 29, scan 48. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 5 |
| SKELETON | 10 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 26 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 24 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:43 UTC  PLACES  places=38 pictures=6 his=5 placed_by_map=46
2026-12-03 15:31:08 UTC  CROP  P01 P01_c01.jpg scan_box=216,76,420,143 size=700x230
2026-12-03 15:31:08 UTC  CROP  P02 P02_c01.jpg scan_box=1224,47,1673,188 size=700x220
2026-12-03 15:31:08 UTC  CROP  P02 P02_c02.jpg scan_box=194,218,868,290 size=700x75
2026-12-03 15:31:08 UTC  CROP  P02 P02_c03.jpg scan_box=871,184,1659,277 size=700x83
2026-12-03 15:31:09 UTC  CROP  P03 P03_c01.jpg scan_box=609,302,686,364 size=700x564
2026-12-03 15:31:09 UTC  CROP  P07 P07_c01.jpg scan_box=230,387,460,457 size=700x213
2026-12-03 15:31:09 UTC  CROP  P09 P09_c01.jpg scan_box=1165,364,1245,447 size=675x700
2026-12-03 15:31:09 UTC  CROP  P11 P11_c01.jpg scan_box=234,489,345,562 size=700x460
2026-12-03 15:31:09 UTC  CROP  P12 P12_c01.jpg scan_box=599,432,1185,513 size=700x97
2026-12-03 15:31:10 UTC  CROP  P12 P12_c02.jpg scan_box=237,583,311,660 size=673x700
2026-12-03 15:31:10 UTC  CROP  P12 P12_c03.jpg scan_box=898,567,1311,669 size=700x173
2026-12-03 15:31:10 UTC  CROP  P13 P13_c01.jpg scan_box=1491,567,1643,650 size=700x382
2026-12-03 15:31:10 UTC  CROP  P14 P14_c01.jpg scan_box=765,761,878,837 size=700x471
2026-12-03 15:31:10 UTC  CROP  P15 P15_c01.jpg scan_box=186,915,502,1009 size=700x208
2026-12-03 15:31:10 UTC  CROP  P16 P16_c01.jpg scan_box=709,876,807,962 size=700x614
2026-12-03 15:31:11 UTC  CROP  P17 P17_c01.jpg scan_box=1032,833,1318,935 size=700x250
2026-12-03 15:31:11 UTC  CROP  P18 P18_c01.jpg scan_box=271,1014,498,1103 size=700x274
2026-12-03 15:31:11 UTC  CROP  P19 P19_c01.jpg scan_box=1140,962,1264,1038 size=700x429
2026-12-03 15:31:11 UTC  CROP  P20 P20_c01.jpg scan_box=421,1125,487,1197 size=642x700
2026-12-03 15:31:11 UTC  CROP  P21 P21_c01.jpg scan_box=509,1115,594,1199 size=700x692
2026-12-03 15:31:12 UTC  CROP  P22 P22_c01.jpg scan_box=1170,1035,1599,1147 size=700x183
2026-12-03 15:32:19 UTC  CROP  P24 P24_c01.jpg scan_box=628,1188,705,1255 size=700x609
2026-12-03 15:32:20 UTC  CROP  P26 P26_c01.jpg scan_box=421,1273,590,1357 size=700x348
2026-12-03 15:32:20 UTC  CROP  P27 P27_c01.jpg scan_box=998,1210,1236,1288 size=700x229
2026-12-03 15:32:20 UTC  CROP  P28 P28_c01.jpg scan_box=1038,1266,1457,1342 size=700x127
2026-12-03 15:32:20 UTC  CROP  P29 P29_c01.jpg scan_box=552,1390,687,1451 size=700x316
2026-12-03 15:32:21 UTC  CROP  P30 P30_c01.jpg scan_box=732,1342,1075,1428 size=700x176
2026-12-03 15:32:21 UTC  CROP  P32 P32_c01.jpg scan_box=1492,1337,1629,1395 size=700x296
2026-12-03 15:32:21 UTC  CROP  P33 P33_c01.jpg scan_box=287,1456,644,1552 size=700x188
2026-12-03 15:32:21 UTC  CROP  P35 P35_c01.jpg scan_box=1080,1491,1336,1577 size=700x235
2026-12-03 15:32:21 UTC  CROP  P37 P37_c01.jpg scan_box=1444,1493,1640,1558 size=700x232
2026-12-03 15:32:22 UTC  CROP  P38 P38_c01.jpg scan_box=1063,1649,1529,1736 size=700x131
2026-12-03 15:32:22 UTC  CROP  P39 P39_c01.jpg scan_box=945,1735,1085,1835 size=700x500
2026-12-03 15:32:22 UTC  CROP  P40 P40_c01.jpg scan_box=296,1868,553,1951 size=700x226
2026-12-03 15:32:22 UTC  CROP  P41 P41_c01.jpg scan_box=769,1872,833,1942 size=640x700
2026-12-03 15:32:22 UTC  CROP  P42 P42_c01.jpg scan_box=1101,1827,1212,1904 size=700x486
2026-12-03 15:32:23 UTC  CROP  P43 P43_c01.jpg scan_box=1196,1893,1302,1972 size=700x522
2026-12-03 15:32:23 UTC  CROP  P44 P44_c01.jpg scan_box=1306,1899,1422,1980 size=700x489
2026-12-03 15:32:23 UTC  CROP  P45 P45_c01.jpg scan_box=463,2004,642,2073 size=700x270
2026-12-03 15:32:23 UTC  CROP  P46 P46_c01.jpg scan_box=1355,1967,1611,2046 size=700x216
2026-12-03 15:32:24 UTC  CROP  P47 P47_c01.jpg scan_box=49,38,157,138 size=700x648 on=page.jpg
2026-12-03 15:34:25 UTC  CROP  P02 P02_c04.jpg scan_box=763,178,1187,239 size=700x101
2026-12-03 15:34:26 UTC  CROP  P40 P40_c02.jpg scan_box=567,1804,934,1898 size=700x179
2026-12-03 15:35:11 UTC  READINGS  places=38 letters=76 seen_sha256=815d4a34f41c88d56d32553082ecc446d9cd147b07c06a1f99eb2212a5561204
2026-12-03 15:38:45 UTC  CROP  X01 X01_c01.jpg scan_box=656,145,839,208 size=700x241 on=G01
2026-12-03 15:38:46 UTC  CROP-REFUSED  P11 used=44 cap=43
2026-12-03 15:42:57 UTC  APPLY  places=38 changed=14 page_sha256=641e6760c0d0adf4725424bc54ccc465dae361cc44abeaf777ad9939a14ba147 answers_sha256=2a90dc4f125677567e3600d99e3e4bf0ce681fb0f75e3346a337aaaf7b54b7ff unknown_commands=0
2026-12-03 15:42:58 UTC  DONE  all conditions hold
2026-12-03 15:44:17 UTC  APPLY  places=38 changed=14 page_sha256=641e6760c0d0adf4725424bc54ccc465dae361cc44abeaf777ad9939a14ba147 answers_sha256=b7959790d6eb8ae2debea10e8c950cd51a696b50c8eb1893e7ee086fcc898141 unknown_commands=0
2026-12-03 15:44:17 UTC  DONE  all conditions hold
2026-12-03 15:44:39 UTC  DONE  all conditions hold
```
