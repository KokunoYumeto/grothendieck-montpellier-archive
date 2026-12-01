# How the run worked: FIXA08_43_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA08_43_028

Page: cote 43, scan 28. Written by tools/done.py from out/progress.log, 2026-12-01 11:23:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:02:09 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=0
2026-12-01 10:04:50 UTC  CROP  P01 P01_c01.jpg scan_box=1341,87,1625,208 size=700x298 on=page.jpg
2026-12-01 10:04:50 UTC  CROP  P02 P02_c01.jpg scan_box=575,207,827,328 size=700x336 on=page.jpg
2026-12-01 10:04:51 UTC  CROP  P03 P03_c01.jpg scan_box=982,207,1118,316 size=700x561 on=page.jpg
2026-12-01 10:04:52 UTC  CROP  P04 P04_c01.jpg scan_box=996,484,1085,530 size=700x362
2026-12-01 10:04:52 UTC  CROP  P05 P05_c01.jpg scan_box=511,675,720,750 size=700x251
2026-12-01 10:04:53 UTC  CROP  P06 P06_c01.jpg scan_box=767,674,981,750 size=700x249
2026-12-01 10:04:53 UTC  CROP  P07 P07_c01.jpg scan_box=1087,807,1370,894 size=700x215
2026-12-01 10:04:54 UTC  CROP  P08 P08_c01.jpg scan_box=487,890,954,1146 size=700x384 on=page.jpg
2026-12-01 10:04:54 UTC  CROP  P08 P08_c02.jpg scan_box=950,902,1274,1063 size=700x348 on=page.jpg
2026-12-01 10:04:55 UTC  CROP  P08 P08_c03.jpg scan_box=1365,906,1757,1083 size=700x316 on=page.jpg
2026-12-01 10:04:55 UTC  CROP  P09 P09_c01.jpg scan_box=678,1501,1050,1698 size=700x371 on=page.jpg
2026-12-01 10:04:56 UTC  CROP  P09 P09_c02.jpg scan_box=1054,1501,1378,1662 size=700x348 on=page.jpg
2026-12-01 10:04:56 UTC  CROP  P09 P09_c03.jpg scan_box=1397,1501,1757,1678 size=700x344 on=page.jpg
2026-12-01 10:05:19 UTC  CROP  P10 P10_c01.jpg scan_box=697,1668,1026,1821 size=700x326
2026-12-01 10:05:20 UTC  CROP  P10 P10_c02.jpg scan_box=996,1718,1387,1839 size=700x217
2026-12-01 10:05:20 UTC  CROP  P11 P11_c01.jpg scan_box=1287,1710,1375,1791 size=700x644
2026-12-01 10:05:21 UTC  CROP  P12 P12_c01.jpg scan_box=1102,1809,1709,1905 size=700x111 on=page.jpg
2026-12-01 10:05:21 UTC  CROP  P13 P13_c01.jpg scan_box=215,1941,479,2097 size=700x414 on=page.jpg
2026-12-01 10:05:22 UTC  CROP  P14 P14_c01.jpg scan_box=1433,2137,1609,2209 size=700x286 on=page.jpg
2026-12-01 10:05:22 UTC  CROP  P15 P15_c01.jpg scan_box=0,1761,367,2217 size=563x700 on=page.jpg
2026-12-01 10:05:23 UTC  CROP  P08 P08_c04.jpg scan_box=870,910,1010,1051 size=695x700 on=page.jpg
2026-12-01 10:05:55 UTC  CROP  P13 P13_c02.jpg scan_box=379,1975,575,2099 size=700x443 on=G06
2026-12-01 10:05:55 UTC  CROP  P12 P12_c02.jpg scan_box=1002,1797,1230,1893 size=700x295 on=page.jpg
2026-12-01 10:05:56 UTC  CROP  P15 P15_c02.jpg scan_box=47,1973,367,2217 size=700x534 on=page.jpg
2026-12-01 10:05:56 UTC  CROP  P02 P02_c02.jpg scan_box=251,191,827,324 size=700x162 on=page.jpg
2026-12-01 10:07:07 UTC  READINGS  places=15 letters=24 seen_sha256=8a3c9f684422b069219a323fa73723ac115fc6c18ac2f965bb989577cd0aa3d6
2026-12-01 10:14:29 UTC  CROP  P14 P14_c02.jpg scan_box=1413,2073,1713,2213 size=700x327 on=page.jpg
2026-12-01 10:14:29 UTC  CROP  P15 P15_c03.jpg scan_box=95,2101,363,2221 size=700x313 on=page.jpg
2026-12-01 10:14:30 UTC  CROP  P15 P15_c04.jpg scan_box=31,1817,351,2049 size=700x508 on=page.jpg
2026-12-01 10:14:30 UTC  CROP  P06 P06_c02.jpg scan_box=768,677,846,740 size=700x565
2026-12-01 10:14:31 UTC  CROP  P10 P10_c03.jpg scan_box=727,1752,885,1826 size=700x328
2026-12-01 10:15:33 UTC  APPLY  places=15 changed=7 page_sha256=1566c69d4a1cdb7ffc20d46ac31cea0787fc1c3e7dcc2489786541a9ed559b85 answers_sha256=13d1a7e8ddf4ef414482ada714e15977c64319b5a0a3d7f1180278b9de292560 unknown_commands=0
2026-12-01 10:16:30 UTC  DONE  all conditions hold
2026-12-01 11:23:21 UTC  DONE  all conditions hold
```
