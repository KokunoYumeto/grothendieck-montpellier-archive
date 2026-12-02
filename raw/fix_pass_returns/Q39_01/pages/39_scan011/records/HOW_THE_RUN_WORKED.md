# How the run worked: Q39_01_39_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q39_01_39_011

Page: cote 39, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:35:11 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=33
2026-12-02 09:38:06 UTC  CROP  P01 P01_c01.jpg scan_box=372,21,900,135 size=700x151
2026-12-02 09:38:06 UTC  CROP  P04 P04_c01.jpg scan_box=667,181,763,261 size=700x583
2026-12-02 09:38:06 UTC  CROP  P06 P06_c01.jpg scan_box=578,340,1026,427 size=700x136
2026-12-02 09:38:06 UTC  CROP  P06 P06_c02.jpg scan_box=1084,335,1438,429 size=700x186
2026-12-02 09:38:06 UTC  CROP  P07 P07_c01.jpg scan_box=1128,483,1659,639 size=700x206
2026-12-02 09:38:07 UTC  CROP  P08 P08_c01.jpg scan_box=625,701,785,800 size=700x433
2026-12-02 09:38:07 UTC  CROP  P10 P10_c01.jpg scan_box=1124,706,1231,794 size=700x576
2026-12-02 09:38:07 UTC  CROP  P11 P11_c01.jpg scan_box=1405,685,1635,798 size=700x344
2026-12-02 09:38:07 UTC  CROP  P13 P13_c01.jpg scan_box=454,978,868,1099 size=700x205 on=G04
2026-12-02 09:38:08 UTC  CROP  P15 P15_c01.jpg scan_box=1209,1021,1563,1104 size=700x164
2026-12-02 09:38:08 UTC  CROP  P17 P17_c01.jpg scan_box=1154,1099,1427,1177 size=700x200
2026-12-02 09:38:08 UTC  CROP  P19 P19_c01.jpg scan_box=1076,1239,1646,1391 size=700x187
2026-12-02 09:38:08 UTC  CROP  P21 P21_c01.jpg scan_box=433,1372,891,1497 size=700x191
2026-12-02 09:38:08 UTC  CROP  P22 P22_c01.jpg scan_box=338,1565,535,1673 size=700x384
2026-12-02 09:38:08 UTC  CROP  P25 P25_c01.jpg scan_box=779,1655,1029,1756 size=700x283
2026-12-02 09:38:09 UTC  CROP  P27 P27_c01.jpg scan_box=1179,1709,1540,1856 size=700x285
2026-12-02 09:38:09 UTC  CROP  P27 P27_c02.jpg scan_box=455,1846,569,1941 size=700x583
2026-12-02 09:38:09 UTC  CROP  P28 P28_c01.jpg scan_box=699,1841,1227,1965 size=700x164
2026-12-02 09:38:09 UTC  CROP  P29 P29_c01.jpg scan_box=1264,1856,1407,1937 size=700x397
2026-12-02 09:38:09 UTC  CROP  P30 P30_c01.jpg scan_box=1009,1917,1320,2025 size=700x243
2026-12-02 09:38:10 UTC  CROP  P31 P31_c01.jpg scan_box=355,2048,628,2150 size=700x262
2026-12-02 09:38:10 UTC  CROP  P33 P33_c01.jpg scan_box=1351,2145,1545,2219 size=700x267
2026-12-02 09:38:10 UTC  CROP  P34 P34_c01.jpg scan_box=26,831,302,1021 size=700x482 on=G03
2026-12-02 09:38:10 UTC  CROP  P35 P35_c01.jpg scan_box=19,883,287,1408 size=357x700 on=page.jpg
2026-12-02 09:38:10 UTC  CROP  P36 P36_c01.jpg scan_box=11,1268,267,1651 size=468x700 on=page.jpg
2026-12-02 09:38:11 UTC  CROP  P37 P37_c01.jpg scan_box=7,1603,195,2236 size=208x700 on=page.jpg
2026-12-02 09:38:11 UTC  CROP  P38 P38_c01.jpg scan_box=191,1547,342,2204 size=161x700 on=page.jpg
2026-12-02 09:40:21 UTC  CROP  P20 P20_c01.jpg scan_box=354,1218,506,1346 size=700x589
2026-12-02 09:40:21 UTC  CROP  P37 P37_c02.jpg scan_box=7,1792,219,1976 size=700x608 on=G07
2026-12-02 09:40:21 UTC  CROP  P38 P38_c02.jpg scan_box=47,1945,334,2275 size=609x700 on=page.jpg
2026-12-02 09:41:18 UTC  CROP  P20 P20_c02.jpg scan_box=302,1383,433,1479 size=700x513 on=G05
2026-12-02 09:43:00 UTC  READINGS  places=27 letters=54 seen_sha256=fdcecdb0ed3da1a445a613eaccfb96921917195b5c3314e0d35f863c4d2f8fdf
2026-12-02 09:44:50 UTC  CROP  P15 P15_c02.jpg scan_box=293,708,613,813 size=700x230 on=G03
2026-12-02 09:44:50 UTC  CROP  P28 P28_c02.jpg scan_box=931,1858,1205,1958 size=700x255 on=G06
2026-12-02 09:44:50 UTC  CROP  X01 X01_c01.jpg scan_box=1140,1123,1394,1197 size=700x204 on=G05
2026-12-02 09:44:51 UTC  CROP  X02 X02_c01.jpg scan_box=1073,1383,1265,1460 size=700x281 on=G05
2026-12-02 09:48:57 UTC  APPLY  places=27 changed=14 page_sha256=23e7dcda59820d3fcf99e678abd928f5d3517be84b156a8af65f81642115eebf answers_sha256=8599e1bfc671d294800a82ab973ff13814d1d1b80ea88670c544c8a8361e6297 unknown_commands=0
2026-12-02 09:48:57 UTC  DONE  all conditions hold
2026-12-02 09:52:25 UTC  DONE  all conditions hold
```
