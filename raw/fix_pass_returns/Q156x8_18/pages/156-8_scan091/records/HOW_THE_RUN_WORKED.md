# How the run worked: Q156x8_18_156-8_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_18_156-8_091

Page: cote 156-8, scan 91. Written by tools/done.py from out/progress.log, 2026-12-03 12:49:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SKELETON | 13 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 12 |
| kept, without a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:32:11 UTC  PLACES  places=25 pictures=7 his=0 placed_by_map=25
2026-12-03 12:32:50 UTC  CROP  P01 P01_c01.jpg scan_box=349,86,527,177 size=700x358
2026-12-03 12:32:51 UTC  CROP  P01 P01_c02.jpg scan_box=1276,139,1634,203 size=700x125
2026-12-03 12:32:51 UTC  CROP  P02 P02_c01.jpg scan_box=1070,283,1455,363 size=700x145
2026-12-03 12:32:51 UTC  CROP  P03 P03_c01.jpg scan_box=1252,439,1394,482 size=700x212
2026-12-03 12:32:51 UTC  CROP  P06 P06_c01.jpg scan_box=1073,483,1405,544 size=700x129
2026-12-03 12:32:51 UTC  CROP  P07 P07_c01.jpg scan_box=1438,477,1526,535 size=700x461
2026-12-03 12:32:51 UTC  CROP  P08 P08_c01.jpg scan_box=427,654,718,712 size=700x140
2026-12-03 12:32:51 UTC  CROP  P09 P09_c01.jpg scan_box=1519,592,1661,678 size=700x424
2026-12-03 12:32:52 UTC  CROP  P13 P13_c01.jpg scan_box=1353,832,1654,908 size=700x177
2026-12-03 12:32:52 UTC  CROP  P14 P14_c01.jpg scan_box=501,1152,924,1320 size=700x278
2026-12-03 12:32:52 UTC  CROP  P14 P14_c02.jpg scan_box=616,1313,1234,1467 size=700x174
2026-12-03 12:32:52 UTC  CROP  P14 P14_c03.jpg scan_box=1188,1308,1661,1460 size=700x225
2026-12-03 12:32:52 UTC  CROP  P17 P17_c01.jpg scan_box=706,1612,968,1706 size=700x251
2026-12-03 12:32:52 UTC  CROP  P18 P18_c01.jpg scan_box=731,1539,1146,1616 size=700x130
2026-12-03 12:32:53 UTC  CROP  P20 P20_c01.jpg scan_box=268,1721,581,1800 size=700x177
2026-12-03 12:32:53 UTC  CROP  P22 P22_c01.jpg scan_box=955,1783,1025,1850 size=700x670 on=G05
2026-12-03 12:32:53 UTC  CROP  P24 P24_c01.jpg scan_box=1130,1908,1626,2126 size=700x308
2026-12-03 12:32:53 UTC  CROP  P24 P24_c02.jpg scan_box=1004,2102,1463,2183 size=700x124
2026-12-03 12:32:53 UTC  CROP  P25 P25_c01.jpg scan_box=419,2237,873,2320 size=700x128
2026-12-03 12:32:53 UTC  CROP  P26 P26_c01.jpg scan_box=45,1373,533,1529 size=700x224
2026-12-03 12:32:53 UTC  CROP  P27 P27_c01.jpg scan_box=31,1537,499,1740 size=700x304
2026-12-03 12:32:53 UTC  CROP  P27 P27_c02.jpg scan_box=36,1733,355,2011 size=700x610
2026-12-03 12:33:41 UTC  CROP  P17 P17_c02.jpg scan_box=1360,1469,1640,1540 size=700x178
2026-12-03 12:33:41 UTC  CROP  P20 P20_c02.jpg scan_box=487,1728,729,1796 size=700x197 on=G05
2026-12-03 12:33:41 UTC  CROP  P27 P27_c03.jpg scan_box=157,1671,527,1846 size=700x331
2026-12-03 12:33:41 UTC  CROP  P01 P01_c03.jpg scan_box=1130,202,1630,265 size=700x88
2026-12-03 12:33:42 UTC  CROP  P14 P14_c04.jpg scan_box=1264,1357,1665,1464 size=700x187
2026-12-03 12:34:26 UTC  READINGS  places=25 letters=50 seen_sha256=a2a2625affc8da7a42d91a43c2f335ac6e6841520f7ddacc9ac18ce3008ac15b
2026-12-03 12:36:23 UTC  APPLY  places=25 changed=5 page_sha256=761c80048cf68e1cc6f9687503e518e296c223e6180a6c14ce2a61ecca9fe431 answers_sha256=c0f7edb1f0c64afc5874b7144b246351fb474f59e01026e7b56f9ced0a3a8c78 unknown_commands=0
2026-12-03 12:36:24 UTC  DONE  all conditions hold
2026-12-03 12:49:08 UTC  APPLY  places=25 changed=5 page_sha256=35fa70cf251421112c9b0328fd63784267a0c869bfa847f53c05a883ad7def5b answers_sha256=e839a74284dc9d25ed42b6c488ceb14e9baf86317c633fd34f89c692e6218bfc unknown_commands=0
2026-12-03 12:49:08 UTC  DONE  all conditions hold
```
