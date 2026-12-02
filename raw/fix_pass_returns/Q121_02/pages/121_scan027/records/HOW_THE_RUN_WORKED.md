# How the run worked: Q121_02_121_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_02_121_027

Page: cote 121, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 17 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:29:49 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=33
2026-12-02 09:31:48 UTC  CROP  P01 P01_c01.jpg scan_box=545,16,1032,70 size=700x78
2026-12-02 09:31:48 UTC  CROP  P02 P02_c01.jpg scan_box=485,59,597,123 size=700x400
2026-12-02 09:31:48 UTC  CROP  P03 P03_c01.jpg scan_box=1025,55,1623,119 size=700x75
2026-12-02 09:31:48 UTC  CROP  P04 P04_c01.jpg scan_box=546,113,638,182 size=700x525
2026-12-02 09:31:49 UTC  CROP  P06 P06_c01.jpg scan_box=951,119,1579,179 size=700x67
2026-12-02 09:31:49 UTC  CROP  P08 P08_c01.jpg scan_box=210,307,825,386 size=700x90
2026-12-02 09:31:49 UTC  CROP  P08 P08_c02.jpg scan_box=937,296,1611,353 size=700x59
2026-12-02 09:31:49 UTC  CROP  P09 P09_c01.jpg scan_box=1215,333,1326,391 size=700x366
2026-12-02 09:31:49 UTC  CROP  P10 P10_c01.jpg scan_box=697,418,815,492 size=700x439
2026-12-02 09:31:49 UTC  CROP  P11 P11_c01.jpg scan_box=566,504,733,577 size=700x306
2026-12-02 09:31:50 UTC  CROP  P14 P14_c01.jpg scan_box=721,794,934,920 size=700x414
2026-12-02 09:31:50 UTC  CROP  P14 P14_c02.jpg scan_box=1248,786,1589,890 size=700x213
2026-12-02 09:31:50 UTC  CROP  P15 P15_c01.jpg scan_box=578,909,694,999 size=700x543
2026-12-02 09:31:50 UTC  CROP  P16 P16_c01.jpg scan_box=901,985,1513,1090 size=700x120
2026-12-02 09:31:50 UTC  CROP  P19 P19_c01.jpg scan_box=894,1362,1103,1465 size=700x345
2026-12-02 09:31:50 UTC  CROP  P19 P19_c02.jpg scan_box=1218,1370,1413,1475 size=700x377
2026-12-02 09:31:50 UTC  CROP  P20 P20_c01.jpg scan_box=321,1459,537,1555 size=700x311
2026-12-02 09:31:51 UTC  CROP  P22 P22_c01.jpg scan_box=797,1921,903,2018 size=700x641
2026-12-02 09:31:51 UTC  CROP  P23 P23_c01.jpg scan_box=932,1912,1194,2029 size=700x313
2026-12-02 09:31:51 UTC  CROP  P24 P24_c01.jpg scan_box=1231,1917,1362,2011 size=700x502
2026-12-02 09:31:51 UTC  CROP  P25 P25_c01.jpg scan_box=1334,1920,1438,2006 size=700x579
2026-12-02 09:31:51 UTC  CROP  P26 P26_c01.jpg scan_box=1525,1926,1601,1999 size=700x672
2026-12-02 09:31:51 UTC  CROP  P27 P27_c01.jpg scan_box=526,2044,680,2110 size=700x300
2026-12-02 09:31:52 UTC  CROP  P28 P28_c01.jpg scan_box=1390,1984,1472,2067 size=692x700
2026-12-02 09:31:52 UTC  CROP  P29 P29_c01.jpg scan_box=1544,2019,1662,2085 size=700x392
2026-12-02 09:31:52 UTC  CROP  P30 P30_c01.jpg scan_box=1231,2137,1400,2217 size=700x331
2026-12-02 09:31:52 UTC  CROP  P31 P31_c01.jpg scan_box=228,2238,433,2314 size=700x260
2026-12-02 09:31:52 UTC  CROP  P32 P32_c01.jpg scan_box=807,2237,1498,2307 size=700x71
2026-12-02 09:31:52 UTC  CROP  P33 P33_c01.jpg scan_box=403,2302,649,2358 size=700x159
2026-12-02 09:31:52 UTC  CROP  P34 P34_c01.jpg scan_box=1098,392,1672,605 size=700x260
2026-12-02 09:31:53 UTC  CROP  P35 P35_c01.jpg scan_box=12,773,349,1323 size=429x700
2026-12-02 09:31:53 UTC  CROP  P36 P36_c01.jpg scan_box=12,1350,337,1824 size=480x700
2026-12-02 09:33:55 UTC  CROP  P06 P06_c02.jpg scan_box=1052,126,1329,177 size=700x129
2026-12-02 09:40:45 UTC  READINGS  places=29 letters=58 seen_sha256=3b67ea7a51bfb06c4b805f3912bd5b377d49ac1a688b618fe98256d51ccfcbe7
2026-12-02 09:42:46 UTC  CROP  P16 P16_c02.jpg scan_box=1167,988,1422,1073 size=700x233
2026-12-02 09:45:45 UTC  APPLY  places=29 changed=16 page_sha256=105346c56a4534ed18ada8ada9b672bdefb2483ad8f449f28b5980a83bd96975 answers_sha256=9010d58ddca1387cbd323dbc72e17a2eb6a67f00394f01a39fa0d61da4742a80 unknown_commands=0
2026-12-02 09:45:46 UTC  DONE  all conditions hold
2026-12-02 09:51:26 UTC  APPLY  places=29 changed=16 page_sha256=105346c56a4534ed18ada8ada9b672bdefb2483ad8f449f28b5980a83bd96975 answers_sha256=1bdb877595412d39d5ca12fe18e23987fbdadcff0972769ca304f258d2dd655f unknown_commands=0
2026-12-02 09:51:26 UTC  DONE  all conditions hold
2026-12-02 09:52:22 UTC  DONE  all conditions hold
```
