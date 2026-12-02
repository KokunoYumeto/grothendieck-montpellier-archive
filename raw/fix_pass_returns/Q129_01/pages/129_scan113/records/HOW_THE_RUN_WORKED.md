# How the run worked: Q129_01_129_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q129_01_129_113

Page: cote 129, scan 113. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 10 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:57:13 UTC  PLACES  places=23 pictures=7 his=10 placed_by_map=25
2026-12-02 08:58:41 UTC  CROP  P01 P01_c01.jpg scan_box=619,229,947,410 size=700x386
2026-12-02 08:58:41 UTC  CROP  P05 P05_c01.jpg scan_box=907,483,1314,577 size=700x162
2026-12-02 08:58:42 UTC  CROP  P07 P07_c01.jpg scan_box=72,760,161,832 size=700x566
2026-12-02 08:58:42 UTC  CROP  P08 P08_c01.jpg scan_box=542,842,777,922 size=700x238
2026-12-02 08:58:42 UTC  CROP  P08 P08_c02.jpg scan_box=906,837,1461,939 size=700x129
2026-12-02 08:58:42 UTC  CROP  P09 P09_c01.jpg scan_box=441,958,639,1064 size=700x375
2026-12-02 08:58:42 UTC  CROP  P10 P10_c01.jpg scan_box=1368,1069,1446,1142 size=700x655
2026-12-02 08:58:42 UTC  CROP  P12 P12_c01.jpg scan_box=558,1197,950,1306 size=700x195
2026-12-02 08:58:42 UTC  CROP  P12 P12_c02.jpg scan_box=555,1316,921,1399 size=700x159
2026-12-02 08:58:42 UTC  CROP  P13 P13_c01.jpg scan_box=183,1592,972,1688 size=700x85
2026-12-02 08:58:43 UTC  CROP  P14 P14_c01.jpg scan_box=958,1682,1163,1767 size=700x290
2026-12-02 08:58:43 UTC  CROP  P15 P15_c01.jpg scan_box=416,1804,740,1880 size=700x164
2026-12-02 08:58:43 UTC  CROP  P16 P16_c01.jpg scan_box=986,1783,1111,1857 size=700x414
2026-12-02 08:58:43 UTC  CROP  P17 P17_c01.jpg scan_box=1031,1868,1298,1936 size=700x178
2026-12-02 08:58:43 UTC  CROP  P18 P18_c01.jpg scan_box=895,1965,1110,2050 size=700x277
2026-12-02 08:58:43 UTC  CROP  P19 P19_c01.jpg scan_box=899,2012,1137,2126 size=700x335
2026-12-02 08:58:44 UTC  CROP  P20 P20_c01.jpg scan_box=610,2148,881,2280 size=700x341
2026-12-02 08:58:44 UTC  CROP  P21 P21_c01.jpg scan_box=934,2147,1092,2209 size=700x275
2026-12-02 08:58:44 UTC  CROP  P22 P22_c01.jpg scan_box=343,2273,820,2342 size=700x101
2026-12-02 08:58:44 UTC  CROP  P23 P23_c01.jpg scan_box=828,2266,918,2335 size=700x537
2026-12-02 08:58:44 UTC  CROP  P24 P24_c01.jpg scan_box=895,2205,1283,2290 size=700x153
2026-12-02 08:58:44 UTC  CROP  P25 P25_c01.jpg scan_box=927,2284,1173,2340 size=700x159
2026-12-02 08:58:44 UTC  CROP  P27 P27_c01.jpg scan_box=490,921,658,1021 size=700x417 on=G02
2026-12-02 08:58:45 UTC  CROP  P29 P29_c01.jpg scan_box=1053,1438,1566,1623 size=700x252 on=G03
2026-12-02 08:58:45 UTC  CROP  P30 P30_c01.jpg scan_box=6,2031,407,2338 size=700x536
2026-12-02 09:01:16 UTC  CROP  P22 P22_c02.jpg scan_box=329,2286,630,2342 size=700x130
2026-12-02 09:01:16 UTC  CROP  P23 P23_c02.jpg scan_box=636,2293,897,2342 size=700x131
2026-12-02 09:01:16 UTC  CROP  P29 P29_c02.jpg scan_box=1542,1432,1665,1586 size=559x700 on=G03
2026-12-02 09:01:16 UTC  CROP  P30 P30_c02.jpg scan_box=181,2079,405,2220 size=700x441
2026-12-02 09:02:26 UTC  READINGS  places=23 letters=45 seen_sha256=312f241e767325260ad1920f4e35737373424b3ab549a67068090464da2fc62e
2026-12-02 09:12:01 UTC  APPLY  places=23 changed=7 page_sha256=5a47a427bdcedf9d5619c4d4af6a50d877535ea1d72053740f730b535d66925a answers_sha256=2964565142a7addb909008e1e16b49081ecac750659a654cb53a27627855521b unknown_commands=0
2026-12-02 09:12:01 UTC  DONE  all conditions hold
2026-12-02 09:12:02 UTC  DONE  all conditions hold
```
