# How the run worked: Q29_24_29_165

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_24_29_165

Page: cote 29, scan 165. Written by tools/done.py from out/progress.log, 2026-12-03 12:51:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 25 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 14 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:38:27 UTC  PLACES  places=30 pictures=5 his=5 placed_by_map=36
2026-12-03 12:40:30 UTC  CROP  P03 P03_c01.jpg scan_box=482,602,811,692 size=700x191
2026-12-03 12:40:30 UTC  CROP  P04 P04_c01.jpg scan_box=1328,540,1522,661 size=700x437
2026-12-03 12:40:31 UTC  CROP  P05 P05_c01.jpg scan_box=292,801,533,873 size=700x209
2026-12-03 12:40:31 UTC  CROP  P06 P06_c01.jpg scan_box=435,904,512,983 size=682x700 on=G02
2026-12-03 12:40:31 UTC  CROP  P07 P07_c01.jpg scan_box=563,905,837,987 size=700x209 on=G02
2026-12-03 12:40:31 UTC  CROP  P07 P07_c02.jpg scan_box=832,906,1028,999 size=700x332 on=G02
2026-12-03 12:40:31 UTC  CROP  P09 P09_c01.jpg scan_box=1300,1142,1478,1219 size=700x303
2026-12-03 12:40:31 UTC  CROP  P10 P10_c01.jpg scan_box=1451,1208,1591,1264 size=700x280
2026-12-03 12:40:32 UTC  CROP  P11 P11_c01.jpg scan_box=1236,1286,1485,1391 size=700x295 on=G03
2026-12-03 12:40:32 UTC  CROP  P12 P12_c01.jpg scan_box=684,1419,804,1529 size=700x642 on=G03
2026-12-03 12:40:32 UTC  CROP  P12 P12_c02.jpg scan_box=794,1421,890,1528 size=628x700 on=G03
2026-12-03 12:40:32 UTC  CROP  P13 P13_c01.jpg scan_box=987,1386,1151,1498 size=700x478 on=G03
2026-12-03 12:40:32 UTC  CROP  P14 P14_c01.jpg scan_box=1097,1424,1177,1499 size=700x656 on=G03
2026-12-03 12:40:32 UTC  CROP  P15 P15_c01.jpg scan_box=1413,1401,1647,1493 size=700x275 on=G03
2026-12-03 12:40:32 UTC  CROP  P17 P17_c01.jpg scan_box=1366,1490,1464,1560 size=700x500 on=G03
2026-12-03 12:40:33 UTC  CROP  P19 P19_c01.jpg scan_box=862,1612,940,1707 size=575x700 on=G04
2026-12-03 12:40:33 UTC  CROP  P20 P20_c01.jpg scan_box=954,1624,1025,1678 size=700x532 on=G04
2026-12-03 12:40:33 UTC  CROP  P21 P21_c01.jpg scan_box=1064,1603,1148,1706 size=571x700 on=G04
2026-12-03 12:41:47 UTC  CROP  P22 P22_c01.jpg scan_box=1260,1580,1537,1658 size=700x197 on=G04
2026-12-03 12:41:48 UTC  CROP  P25 P25_c01.jpg scan_box=845,1716,1160,1799 size=700x184 on=G04
2026-12-03 12:41:48 UTC  CROP  P28 P28_c01.jpg scan_box=394,1835,617,1923 size=700x276 on=G05
2026-12-03 12:41:48 UTC  CROP  P28 P28_c02.jpg scan_box=421,1925,621,2005 size=700x280 on=G05
2026-12-03 12:41:48 UTC  CROP  P29 P29_c01.jpg scan_box=758,1837,904,1912 size=700x360 on=G05
2026-12-03 12:41:48 UTC  CROP  P30 P30_c01.jpg scan_box=1353,1799,1468,1879 size=700x487 on=G04
2026-12-03 12:41:48 UTC  CROP  P31 P31_c01.jpg scan_box=1133,1946,1444,2034 size=700x198 on=G05
2026-12-03 12:41:48 UTC  CROP  P32 P32_c01.jpg scan_box=589,2071,694,2225 size=477x700 on=G05
2026-12-03 12:41:49 UTC  CROP  P32 P32_c02.jpg scan_box=1413,2028,1510,2102 size=700x534 on=G05
2026-12-03 12:41:49 UTC  CROP  P33 P33_c01.jpg scan_box=727,2119,879,2208 size=700x410
2026-12-03 12:41:49 UTC  CROP  P34 P34_c01.jpg scan_box=396,2205,501,2274 size=700x460
2026-12-03 12:41:49 UTC  CROP  P35 P35_c01.jpg scan_box=929,2182,1028,2270 size=700x622
2026-12-03 12:41:49 UTC  CROP  P36 P36_c01.jpg scan_box=1051,2165,1623,2261 size=700x117
2026-12-03 12:43:32 UTC  READINGS  places=30 letters=59 seen_sha256=8bbd262902e463873291628b20e7fe2e866dd90b8fc60fa5eaf6c2d6e3f2d8d0
2026-12-03 12:45:00 UTC  CROP  P30 P30_c02.jpg scan_box=403,2044,481,2116 size=700x646 on=G05
2026-12-03 12:45:01 UTC  CROP  P33 P33_c02.jpg scan_box=373,2084,932,2269 size=700x232 on=G05
2026-12-03 12:45:01 UTC  CROP  X01 X01_c01.jpg scan_box=1236,1331,1354,1396 size=700x386 on=G03
2026-12-03 12:48:19 UTC  CROP  X02 X02_c01.jpg scan_box=957,2102,1440,2252 size=700x217 on=G05
2026-12-03 12:50:12 UTC  APPLY-STOPPED  out/extra.tsv, row 3: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 12:50:36 UTC  APPLY  places=30 changed=15 page_sha256=c257b208fbcb55adf6b2122991c17293cc7e38c4ad28b9faa50942f771e7694d answers_sha256=9406b75064ce421403ac1d25e22098fa4bf9ac6f8d3c4f0e2598ecf2274283b9 unknown_commands=0
2026-12-03 12:50:36 UTC  DONE  all conditions hold
2026-12-03 12:51:10 UTC  DONE  all conditions hold
```
