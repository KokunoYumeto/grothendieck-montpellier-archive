# How the run worked: P78_09_78_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_09_78_042

Page: cote 78, scan 42. Written by tools/done.py from out/progress.log, 2026-12-01 18:37:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:32:39 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=16
2026-12-01 18:33:41 UTC  CROP  P01 P01_c01.jpg scan_box=989,162,1126,232 size=700x358
2026-12-01 18:33:42 UTC  CROP  P02 P02_c01.jpg scan_box=1324,119,1535,255 size=700x451
2026-12-01 18:33:42 UTC  CROP  P03 P03_c01.jpg scan_box=276,801,505,866 size=700x199
2026-12-01 18:33:43 UTC  CROP  P05 P05_c01.jpg scan_box=228,941,656,1036 size=700x155
2026-12-01 18:33:43 UTC  CROP  P06 P06_c01.jpg scan_box=1168,1082,1277,1180 size=700x629
2026-12-01 18:33:44 UTC  CROP  P06 P06_c02.jpg scan_box=1058,1193,1285,1329 size=700x419
2026-12-01 18:33:45 UTC  CROP  P07 P07_c01.jpg scan_box=1396,1560,1509,1672 size=700x694
2026-12-01 18:33:45 UTC  CROP  P08 P08_c01.jpg scan_box=390,1705,632,1805 size=700x289
2026-12-01 18:33:46 UTC  CROP  P09 P09_c01.jpg scan_box=687,1778,772,1852 size=700x609
2026-12-01 18:33:46 UTC  CROP  P10 P10_c01.jpg scan_box=329,1848,443,1921 size=700x448
2026-12-01 18:33:47 UTC  CROP  P11 P11_c01.jpg scan_box=425,1854,825,1920 size=700x116
2026-12-01 18:33:47 UTC  CROP  P12 P12_c01.jpg scan_box=804,1840,1221,1924 size=700x141
2026-12-01 18:33:48 UTC  CROP  P13 P13_c01.jpg scan_box=1234,1827,1660,1897 size=700x115
2026-12-01 18:33:48 UTC  CROP  P15 P15_c01.jpg scan_box=535,2108,784,2188 size=700x225
2026-12-01 18:33:49 UTC  CROP  P17 P17_c01.jpg scan_box=16,1240,284,1656 size=451x700
2026-12-01 18:33:50 UTC  CROP  P17 P17_c02.jpg scan_box=16,1636,284,2044 size=460x700
2026-12-01 18:35:01 UTC  READINGS  places=14 letters=28 seen_sha256=ef11b7cf921f8719ba19f1424c06244075fcec1386dbc1c4c6a816fa74083270
2026-12-01 18:35:48 UTC  CROP  P14 P14_c01.jpg scan_box=1234,1894,1670,1966 size=700x116
2026-12-01 18:37:06 UTC  APPLY  places=14 changed=1 page_sha256=a7f223b25041786f1ce15a7a35e3bb585636f61ad70a057830bc27d54bae95f4 answers_sha256=656deb5231999d5cb4e960a19c7dd882bb82bb27905008eea02bbae8b4bab53d unknown_commands=0
2026-12-01 18:37:08 UTC  DONE  all conditions hold
```
