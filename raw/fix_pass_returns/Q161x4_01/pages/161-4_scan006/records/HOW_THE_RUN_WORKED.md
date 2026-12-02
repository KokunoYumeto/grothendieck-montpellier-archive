# How the run worked: Q161x4_01_161-4_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_01_161-4_006

Page: cote 161-4, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 08:47:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 11 |
| SENSE | 4 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 15 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:27:32 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=35
2026-12-02 08:28:09 UTC  CROP  P01 P01_c01.jpg scan_box=405,131,514,189 size=700x372
2026-12-02 08:28:09 UTC  CROP  P02 P02_c01.jpg scan_box=729,117,1127,194 size=700x135
2026-12-02 08:28:09 UTC  CROP  P03 P03_c01.jpg scan_box=1316,52,1695,199 size=700x272
2026-12-02 08:28:10 UTC  CROP  P04 P04_c01.jpg scan_box=253,224,417,293 size=700x295
2026-12-02 08:28:10 UTC  CROP  P05 P05_c01.jpg scan_box=575,283,1045,365 size=700x122
2026-12-02 08:28:10 UTC  CROP  P06 P06_c01.jpg scan_box=124,231,477,456 size=700x446
2026-12-02 08:28:10 UTC  CROP  P07 P07_c01.jpg scan_box=104,393,476,562 size=700x318
2026-12-02 08:28:10 UTC  CROP  P09 P09_c01.jpg scan_box=385,560,611,637 size=700x238
2026-12-02 08:28:10 UTC  CROP  P10 P10_c01.jpg scan_box=330,810,567,889 size=700x233
2026-12-02 08:28:10 UTC  CROP  P11 P11_c01.jpg scan_box=564,875,1005,969 size=700x149
2026-12-02 08:28:11 UTC  CROP  P13 P13_c01.jpg scan_box=406,1052,676,1114 size=700x161
2026-12-02 08:28:11 UTC  CROP  P14 P14_c01.jpg scan_box=484,1087,1148,1264 size=700x187
2026-12-02 08:28:11 UTC  CROP  P15 P15_c01.jpg scan_box=234,1299,480,1382 size=700x236
2026-12-02 08:28:11 UTC  CROP  P16 P16_c01.jpg scan_box=887,1280,1041,1352 size=700x327
2026-12-02 08:28:11 UTC  CROP  P17 P17_c01.jpg scan_box=1213,1280,1366,1347 size=700x307
2026-12-02 08:28:11 UTC  CROP  P18 P18_c01.jpg scan_box=709,1421,1329,1500 size=700x89
2026-12-02 08:28:11 UTC  CROP  P19 P19_c01.jpg scan_box=162,1483,579,1654 size=700x287
2026-12-02 08:28:11 UTC  CROP  P24 P24_c01.jpg scan_box=948,1728,1069,1796 size=700x393
2026-12-02 08:28:12 UTC  CROP  P25 P25_c01.jpg scan_box=1052,1727,1393,1792 size=700x133
2026-12-02 08:28:12 UTC  CROP  P26 P26_c01.jpg scan_box=1406,1704,1730,1797 size=700x201
2026-12-02 08:28:12 UTC  CROP  P27 P27_c01.jpg scan_box=854,1770,1192,1834 size=700x133
2026-12-02 08:28:12 UTC  CROP  P28 P28_c01.jpg scan_box=1263,1761,1723,1922 size=700x245
2026-12-02 08:28:12 UTC  CROP  P29 P29_c01.jpg scan_box=512,1807,662,1877 size=700x327
2026-12-02 08:28:12 UTC  CROP  P30 P30_c01.jpg scan_box=220,1874,288,1957 size=573x700
2026-12-02 08:28:12 UTC  CROP  P31 P31_c01.jpg scan_box=268,1883,889,2000 size=700x132
2026-12-02 08:28:13 UTC  CROP  P33 P33_c01.jpg scan_box=449,2033,785,2104 size=700x148
2026-12-02 08:28:13 UTC  CROP  P35 P35_c01.jpg scan_box=412,2087,1160,2217 size=700x122
2026-12-02 08:28:13 UTC  CROP  P36 P36_c01.jpg scan_box=1232,1179,1601,1288 size=700x207 on=G04
2026-12-02 08:28:13 UTC  CROP  P37 P37_c01.jpg scan_box=1146,2079,1720,2169 size=700x110 on=G06
2026-12-02 08:28:13 UTC  CROP  P07 P07_c02.jpg scan_box=104,410,369,504 size=700x248 on=G02
2026-12-02 08:28:13 UTC  CROP  P19 P19_c02.jpg scan_box=222,1698,603,1783 size=700x156 on=G05
2026-12-02 08:28:14 UTC  CROP  P35 P35_c02.jpg scan_box=898,2141,1384,2214 size=700x105 on=G06
2026-12-02 08:30:07 UTC  READINGS  places=30 letters=58 seen_sha256=e110cfbb90d3b4aad40453eecb298a9f471cddd7ec3588089d08900e014df907
2026-12-02 08:31:36 UTC  CROP  P09 P09_c02.jpg scan_box=400,564,471,633 size=700x680 on=G02
2026-12-02 08:31:36 UTC  CROP  P24 P24_c02.jpg scan_box=1066,1731,1255,1796 size=700x241 on=G05
2026-12-02 08:31:36 UTC  CROP  P18 P18_c02.jpg scan_box=709,1428,936,1500 size=700x222 on=G04
2026-12-02 08:31:36 UTC  CROP  P37 P37_c02.jpg scan_box=1439,2106,1718,2185 size=700x198 on=G06
2026-12-02 08:31:36 UTC  CROP  P17 P17_c02.jpg scan_box=1222,1288,1572,1353 size=700x130 on=G04
2026-12-02 08:31:36 UTC  CROP  P05 P05_c02.jpg scan_box=846,278,1023,347 size=700x273 on=G01
2026-12-02 08:36:35 UTC  APPLY  places=30 changed=16 page_sha256=54925beea87573e3e03caccac9c2a40d357cde6565cc526bb2cee6b7ca94cded answers_sha256=952e82826b31bbb0909174f56b63f893a9cfe565fc5b0a86ac252fdd08f7c9f5 unknown_commands=0
2026-12-02 08:36:35 UTC  DONE  all conditions hold
2026-12-02 08:47:26 UTC  DONE  all conditions hold
```
