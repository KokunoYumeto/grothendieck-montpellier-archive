# How the run worked: Q121_08_121_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_08_121_059

Page: cote 121, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 29 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| PLAIN | 1 |
| SKELETON | 5 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 31 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 24 |
| kept, without a close-up | 3 |

Changed without a close-up: P28 (none (G05 x0.93)).

## The log

```
2026-12-02 08:18:56 UTC  PLACES  places=36 pictures=6 his=0 placed_by_map=45
2026-12-02 08:21:19 UTC  CROP  P01 P01_c01.jpg scan_box=1440,220,1647,307 size=700x294
2026-12-02 08:21:19 UTC  CROP  P01 P01_c02.jpg scan_box=426,298,768,358 size=700x123
2026-12-02 08:21:19 UTC  CROP  P04 P04_c01.jpg scan_box=360,698,504,757 size=700x287
2026-12-02 08:21:20 UTC  CROP  P06 P06_c01.jpg scan_box=368,762,516,816 size=700x255
2026-12-02 08:21:20 UTC  CROP  P08 P08_c01.jpg scan_box=751,762,1067,826 size=700x142
2026-12-02 08:21:20 UTC  CROP  P09 P09_c01.jpg scan_box=1351,758,1531,813 size=700x214
2026-12-02 08:21:20 UTC  CROP  P10 P10_c01.jpg scan_box=373,829,469,874 size=700x328
2026-12-02 08:21:21 UTC  CROP  P11 P11_c01.jpg scan_box=559,809,929,882 size=700x138
2026-12-02 08:21:21 UTC  CROP  P12 P12_c01.jpg scan_box=804,811,1079,872 size=700x155
2026-12-02 08:21:21 UTC  CROP  P16 P16_c01.jpg scan_box=428,956,568,1030 size=700x370
2026-12-02 08:21:21 UTC  CROP  P18 P18_c01.jpg scan_box=643,1209,1025,1283 size=700x136
2026-12-02 08:21:21 UTC  CROP  P20 P20_c01.jpg scan_box=1508,1293,1615,1364 size=700x464
2026-12-02 08:21:22 UTC  CROP  P21 P21_c01.jpg scan_box=206,1463,280,1557 size=551x700
2026-12-02 08:21:22 UTC  CROP  P22 P22_c01.jpg scan_box=641,1263,1038,1371 size=700x190
2026-12-02 08:21:22 UTC  CROP  P23 P23_c01.jpg scan_box=1384,1461,1492,1521 size=700x389
2026-12-02 08:21:22 UTC  CROP  P24 P24_c01.jpg scan_box=289,1537,480,1635 size=700x359
2026-12-02 08:21:22 UTC  CROP  P25 P25_c01.jpg scan_box=695,1545,781,1628 size=700x676
2026-12-02 08:21:22 UTC  CROP  P26 P26_c01.jpg scan_box=276,1760,468,1832 size=700x262
2026-12-02 08:21:23 UTC  CROP  P30 P30_c01.jpg scan_box=273,1874,721,1948 size=700x116
2026-12-02 08:21:23 UTC  CROP  P31 P31_c01.jpg scan_box=1055,1798,1664,1889 size=700x105
2026-12-02 08:21:23 UTC  CROP  P32 P32_c01.jpg scan_box=355,1934,492,2002 size=700x347
2026-12-02 08:21:23 UTC  CROP  P33 P33_c01.jpg scan_box=363,1941,476,2010 size=700x427
2026-12-02 08:21:23 UTC  CROP  P34 P34_c01.jpg scan_box=397,2089,512,2178 size=700x542
2026-12-02 08:21:24 UTC  CROP  P36 P36_c01.jpg scan_box=824,2102,974,2175 size=700x341
2026-12-02 08:21:24 UTC  CROP  P37 P37_c01.jpg scan_box=1170,2083,1378,2149 size=700x222
2026-12-02 08:21:24 UTC  CROP  P38 P38_c01.jpg scan_box=1380,2066,1454,2163 size=534x700
2026-12-02 08:21:24 UTC  CROP  P39 P39_c01.jpg scan_box=853,2148,1145,2202 size=700x129
2026-12-02 08:21:24 UTC  CROP  P40 P40_c01.jpg scan_box=258,2185,778,2232 size=700x63
2026-12-02 08:21:24 UTC  CROP  P42 P42_c01.jpg scan_box=967,2179,1102,2239 size=700x311
2026-12-02 08:21:24 UTC  CROP  P43 P43_c01.jpg scan_box=1014,2204,1187,2278 size=700x299
2026-12-02 08:21:25 UTC  CROP  P44 P44_c01.jpg scan_box=237,2270,411,2336 size=700x266
2026-12-02 08:21:25 UTC  CROP  P45 P45_c01.jpg scan_box=521,2264,755,2337 size=700x218
2026-12-02 08:21:25 UTC  CROP  P46 P46_c01.jpg scan_box=7,1377,216,1969 size=247x700
2026-12-02 08:21:25 UTC  CROP  P46 P46_c02.jpg scan_box=7,850,216,1398 size=267x700
2026-12-02 08:21:25 UTC  CROP  P46 P46_c03.jpg scan_box=7,359,216,894 size=273x700
2026-12-02 08:21:25 UTC  CROP  P46 P46_c04.jpg scan_box=7,0,208,391 size=360x700
2026-12-02 08:22:39 UTC  CROP  P33 P33_c02.jpg scan_box=504,1938,1154,2014 size=700x82
2026-12-02 08:22:40 UTC  CROP  P22 P22_c02.jpg scan_box=258,1413,924,1549 size=700x143
2026-12-02 08:23:49 UTC  READINGS  places=36 letters=70 seen_sha256=8b0886fe48cf3bc61fef6b5795a99443245257d55cc3d50ad5c1d11a1295f37b
2026-12-02 08:24:55 UTC  CROP  P22 P22_c03.jpg scan_box=942,1260,1033,1356 size=664x700
2026-12-02 08:27:51 UTC  APPLY  places=36 changed=10 page_sha256=752a71326278df9e3749e4fc8e6bf323af1915236a447ae77c32c29723ea8972 answers_sha256=9df6b12de04e5084654bb46c413c10661120ea8a5cdab179cc28c378e0ad487e unknown_commands=0
2026-12-02 08:27:51 UTC  DONE  all conditions hold
2026-12-02 09:03:14 UTC  DONE  all conditions hold
```
