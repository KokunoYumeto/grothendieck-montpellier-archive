# How the run worked: Q64_12_64_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_12_64_010

Page: cote 64, scan 10. Written by tools/done.py from out/progress.log, 2026-12-03 12:30:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:18:43 UTC  PLACES  places=24 pictures=8 his=0 placed_by_map=38
2026-12-03 12:20:13 UTC  CROP  P01 P01_c01.jpg scan_box=524,62,758,177 size=700x344
2026-12-03 12:20:13 UTC  CROP  P03 P03_c01.jpg scan_box=1406,239,1508,307 size=700x467
2026-12-03 12:20:13 UTC  CROP  P04 P04_c01.jpg scan_box=606,308,931,386 size=700x168
2026-12-03 12:20:13 UTC  CROP  P05 P05_c01.jpg scan_box=1455,310,1593,402 size=700x467
2026-12-03 12:20:13 UTC  CROP  P08 P08_c01.jpg scan_box=1107,699,1652,793 size=700x121
2026-12-03 12:20:13 UTC  CROP  P09 P09_c01.jpg scan_box=518,837,1017,945 size=700x152
2026-12-03 12:20:14 UTC  CROP  P10 P10_c01.jpg scan_box=799,886,1297,985 size=700x139
2026-12-03 12:20:14 UTC  CROP  P14 P14_c01.jpg scan_box=401,1156,696,1252 size=700x228
2026-12-03 12:20:14 UTC  CROP  P16 P16_c01.jpg scan_box=1164,1142,1349,1229 size=700x329
2026-12-03 12:20:14 UTC  CROP  P18 P18_c01.jpg scan_box=416,1237,880,1338 size=700x152
2026-12-03 12:20:14 UTC  CROP  P21 P21_c01.jpg scan_box=654,1396,1030,1482 size=700x160
2026-12-03 12:20:14 UTC  CROP  P23 P23_c01.jpg scan_box=1303,1372,1656,1449 size=700x153
2026-12-03 12:20:15 UTC  CROP  P25 P25_c01.jpg scan_box=978,1560,1091,1636 size=700x471
2026-12-03 12:20:15 UTC  CROP  P26 P26_c01.jpg scan_box=478,1664,579,1741 size=700x534
2026-12-03 12:20:15 UTC  CROP  P28 P28_c01.jpg scan_box=673,1786,770,1861 size=700x541
2026-12-03 12:20:15 UTC  CROP  P28 P28_c02.jpg scan_box=784,1761,1031,1865 size=700x295
2026-12-03 12:20:15 UTC  CROP  P29 P29_c01.jpg scan_box=1596,1768,1666,1838 size=700x700
2026-12-03 12:20:15 UTC  CROP  P30 P30_c01.jpg scan_box=545,1905,810,1979 size=700x195
2026-12-03 12:20:16 UTC  CROP  P32 P32_c01.jpg scan_box=1166,1875,1278,1954 size=700x494
2026-12-03 12:20:16 UTC  CROP  P33 P33_c01.jpg scan_box=609,1997,724,2070 size=700x444
2026-12-03 12:20:16 UTC  CROP  P34 P34_c01.jpg scan_box=1553,1918,1665,1988 size=700x438
2026-12-03 12:20:16 UTC  CROP  P36 P36_c01.jpg scan_box=1173,2095,1665,2159 size=700x91
2026-12-03 12:20:16 UTC  CROP  P38 P38_c01.jpg scan_box=361,2206,1063,2296 size=700x90 on=M01
2026-12-03 12:20:16 UTC  CROP  P41 P41_c01.jpg scan_box=22,1918,604,2152 size=700x281 on=M01
2026-12-03 12:20:16 UTC  CROP  P41 P41_c02.jpg scan_box=571,1719,1091,1968 size=700x335 on=M01
2026-12-03 12:20:17 UTC  CROP  P41 P41_c03.jpg scan_box=1106,1616,1393,1776 size=700x390
2026-12-03 12:20:17 UTC  CROP  P42 P42_c01.jpg scan_box=35,2099,474,2344 size=700x391 on=M01
2026-12-03 12:21:51 UTC  CROP  X01 X01_c01.jpg scan_box=1452,1122,1660,1218 size=700x323 on=G04
2026-12-03 12:21:51 UTC  CROP  X02 X02_c01.jpg scan_box=867,1330,1010,1412 size=700x401 on=G04
2026-12-03 12:23:59 UTC  READINGS  places=24 letters=48 seen_sha256=f2190f21d16b5400daeed214944d54325f6a1eb7a6bbf0dd15fe342f26796e7f
2026-12-03 12:26:34 UTC  CROP  P35 P35_c01.jpg scan_box=789,2101,927,2179 size=700x396 on=G06
2026-12-03 12:26:34 UTC  CROP  X03 X03_c01.jpg scan_box=427,1280,865,1352 size=700x115 on=G04
2026-12-03 12:30:37 UTC  APPLY  places=24 changed=10 page_sha256=bc8827d5628ed7a3f3a1286a90aa67f5baf17fd2dea5741aaf220f9bd08091e0 answers_sha256=5b8c56f14b97542be02192f41bbb317bd2f54ed854ad63931d3172302f158e7a unknown_commands=0
2026-12-03 12:30:37 UTC  DONE  all conditions hold
```
