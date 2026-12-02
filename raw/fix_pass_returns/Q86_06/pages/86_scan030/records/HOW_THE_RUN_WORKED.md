# How the run worked: Q86_06_86_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_06_86_030

Page: cote 86, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 12:03:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 7 |
| PLAIN | 3 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 22 |
| low | 6 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:32:04 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=29
2026-12-02 11:34:15 UTC  CROP  P02 P02_c01.jpg scan_box=1374,194,1660,282 size=700x215
2026-12-02 11:34:15 UTC  CROP  P04 P04_c01.jpg scan_box=685,490,828,565 size=700x367
2026-12-02 11:34:16 UTC  CROP  P05 P05_c01.jpg scan_box=679,758,942,845 size=700x232
2026-12-02 11:34:16 UTC  CROP  P06 P06_c01.jpg scan_box=344,831,958,928 size=700x111
2026-12-02 11:34:16 UTC  CROP  P06 P06_c02.jpg scan_box=935,765,1606,910 size=700x151
2026-12-02 11:34:16 UTC  CROP  P09 P09_c01.jpg scan_box=719,926,848,996 size=700x380
2026-12-02 11:34:16 UTC  CROP  P10 P10_c01.jpg scan_box=1277,884,1368,945 size=700x469
2026-12-02 11:34:16 UTC  CROP  P11 P11_c01.jpg scan_box=640,988,888,1085 size=700x274
2026-12-02 11:34:17 UTC  CROP  P13 P13_c01.jpg scan_box=1051,1162,1420,1305 size=700x271
2026-12-02 11:34:17 UTC  CROP  P14 P14_c01.jpg scan_box=81,1072,272,1258 size=700x682
2026-12-02 11:34:17 UTC  CROP  P16 P16_c01.jpg scan_box=1368,1349,1472,1425 size=700x512
2026-12-02 11:34:17 UTC  CROP  P17 P17_c01.jpg scan_box=466,1595,843,1743 size=700x275
2026-12-02 11:34:17 UTC  CROP  P18 P18_c01.jpg scan_box=1368,1498,1671,1584 size=700x199
2026-12-02 11:34:17 UTC  CROP  P19 P19_c01.jpg scan_box=964,1637,1183,1729 size=700x294
2026-12-02 11:34:17 UTC  CROP  P20 P20_c01.jpg scan_box=1051,1756,1161,1832 size=700x484
2026-12-02 11:34:18 UTC  CROP  P21 P21_c01.jpg scan_box=1466,1703,1632,1782 size=700x333
2026-12-02 11:34:31 UTC  CROP  P22 P22_c01.jpg scan_box=543,1882,641,1948 size=700x471
2026-12-02 11:34:31 UTC  CROP  P23 P23_c01.jpg scan_box=781,1851,922,1929 size=700x387
2026-12-02 11:34:31 UTC  CROP  P24 P24_c01.jpg scan_box=1083,1823,1341,1914 size=700x247
2026-12-02 11:34:31 UTC  CROP  P25 P25_c01.jpg scan_box=969,2058,1198,2136 size=700x238
2026-12-02 11:34:31 UTC  CROP  P26 P26_c01.jpg scan_box=843,2120,979,2191 size=700x365
2026-12-02 11:34:32 UTC  CROP  P27 P27_c01.jpg scan_box=1051,2095,1645,2170 size=700x88
2026-12-02 11:34:32 UTC  CROP  P28 P28_c01.jpg scan_box=1223,2143,1660,2225 size=700x131
2026-12-02 11:34:32 UTC  CROP  P29 P29_c01.jpg scan_box=787,2196,1137,2279 size=700x166
2026-12-02 11:34:32 UTC  CROP  P30 P30_c01.jpg scan_box=1215,2194,1562,2275 size=700x163
2026-12-02 11:34:32 UTC  CROP  P31 P31_c01.jpg scan_box=90,1540,337,1793 size=683x700
2026-12-02 11:34:32 UTC  CROP  P32 P32_c01.jpg scan_box=363,1907,457,2003 size=685x700
2026-12-02 11:34:33 UTC  CROP  P33 P33_c01.jpg scan_box=351,1940,439,2013 size=700x581
2026-12-02 11:34:33 UTC  CROP  P34 P34_c01.jpg scan_box=443,1933,526,2008 size=700x633
2026-12-02 11:34:33 UTC  CROP  P35 P35_c01.jpg scan_box=346,1997,423,2067 size=700x636
2026-12-02 11:34:33 UTC  CROP  P36 P36_c01.jpg scan_box=349,1938,523,2068 size=700x523
2026-12-02 11:34:33 UTC  CROP  P37 P37_c01.jpg scan_box=419,1990,479,2057 size=627x700
2026-12-02 11:34:33 UTC  CROP  P40 P40_c01.jpg scan_box=393,2103,621,2280 size=700x543
2026-12-02 11:34:34 UTC  CROP  P41 P41_c01.jpg scan_box=392,2098,467,2160 size=700x579
2026-12-02 11:34:34 UTC  CROP  P42 P42_c01.jpg scan_box=545,2103,622,2166 size=700x573
2026-12-02 11:35:05 UTC  CROP  P24 P24_c02.jpg scan_box=1344,1825,1422,1903 size=700x700
2026-12-02 11:35:05 UTC  CROP  P29 P29_c02.jpg scan_box=781,2225,1199,2326 size=700x169
2026-12-02 11:37:12 UTC  READINGS  places=34 letters=67 seen_sha256=1f457567f8f5dc93b5623fc45f72a8de93eb31a6afe71fcfb4b4507d0d217403
2026-12-02 11:38:59 UTC  CROP  P06 P06_c03.jpg scan_box=703,827,948,915 size=700x251
2026-12-02 11:38:59 UTC  CROP  P41 P41_c02.jpg scan_box=389,2216,454,2282 size=689x700
2026-12-02 11:39:00 UTC  CROP  P42 P42_c02.jpg scan_box=556,2205,622,2282 size=600x700
2026-12-02 11:43:04 UTC  APPLY  places=34 changed=12 page_sha256=7d4964e1e65adcee5ca965a4e97fbde18a959733a7395b5270bf588def73c3b5 answers_sha256=60c9e16f48d8290da8f3dafa75a038c5c23068d4efe137877ddb422db7890357 unknown_commands=0
2026-12-02 11:43:04 UTC  DONE  all conditions hold
2026-12-02 12:01:39 UTC  DONE  all conditions hold
2026-12-02 12:03:25 UTC  DONE  all conditions hold
```
