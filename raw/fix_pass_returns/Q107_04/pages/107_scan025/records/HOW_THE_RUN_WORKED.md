# How the run worked: Q107_04_107_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q107_04_107_025

Page: cote 107, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 11:55:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:26:40 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=25
2026-12-02 11:30:23 UTC  CROP  P01 P01_c01.jpg scan_box=1096,31,1159,138 size=412x700
2026-12-02 11:30:24 UTC  CROP  P02 P02_c01.jpg scan_box=556,238,681,330 size=700x515
2026-12-02 11:30:24 UTC  CROP  P02 P02_c02.jpg scan_box=1104,239,1403,347 size=700x253
2026-12-02 11:30:24 UTC  CROP  P03 P03_c01.jpg scan_box=326,373,690,505 size=700x254
2026-12-02 11:30:24 UTC  CROP  P04 P04_c01.jpg scan_box=809,476,1113,574 size=700x226
2026-12-02 11:30:24 UTC  CROP  P06 P06_c01.jpg scan_box=275,803,535,895 size=700x248
2026-12-02 11:30:24 UTC  CROP  P09 P09_c01.jpg scan_box=662,895,1308,1045 size=700x163 on=G03
2026-12-02 11:30:25 UTC  CROP  P09 P09_c02.jpg scan_box=775,978,1219,1254 size=700x435 on=G03
2026-12-02 11:30:25 UTC  CROP  P12 P12_c01.jpg scan_box=308,1099,533,1352 size=623x700
2026-12-02 11:30:25 UTC  CROP  P12 P12_c02.jpg scan_box=202,1269,628,1595 size=700x536
2026-12-02 11:30:25 UTC  CROP  P15 P15_c01.jpg scan_box=588,1661,1529,1915 size=700x189
2026-12-02 11:30:25 UTC  CROP  P15 P15_c02.jpg scan_box=571,1908,1159,2207 size=700x356
2026-12-02 11:30:26 UTC  CROP  P16 P16_c01.jpg scan_box=956,1896,1280,2001 size=700x227
2026-12-02 11:30:26 UTC  CROP  P17 P17_c01.jpg scan_box=1063,1896,1485,2216 size=700x531
2026-12-02 11:30:26 UTC  CROP  P18 P18_c01.jpg scan_box=490,2283,979,2426 size=700x205
2026-12-02 11:30:26 UTC  CROP  P19 P19_c01.jpg scan_box=1295,2253,1768,2372 size=700x176
2026-12-02 11:30:26 UTC  CROP  P20 P20_c01.jpg scan_box=1611,2360,1949,2458 size=700x203
2026-12-02 11:30:27 UTC  CROP  P21 P21_c01.jpg scan_box=1979,2339,2210,2442 size=700x312
2026-12-02 11:30:27 UTC  CROP  P22 P22_c01.jpg scan_box=1609,2448,1941,2541 size=700x196
2026-12-02 11:30:27 UTC  CROP  P24 P24_c01.jpg scan_box=1187,2556,1604,2670 size=700x191 on=G06
2026-12-02 11:30:27 UTC  CROP  P25 P25_c01.jpg scan_box=1168,2646,1467,2791 size=700x339
2026-12-02 11:30:28 UTC  CROP  P25 P25_c02.jpg scan_box=1472,2635,1853,2744 size=700x200
2026-12-02 11:34:12 UTC  CROP  P15 P15_c03.jpg scan_box=820,1724,983,2142 size=273x700
2026-12-02 11:34:12 UTC  CROP  P18 P18_c02.jpg scan_box=784,2311,924,2399 size=700x440
2026-12-02 11:36:31 UTC  READINGS  places=17 letters=34 seen_sha256=a5b0c2beece3cb7a80ef8dd8ed2217ed8ff7050a9f2c2855de4cc7864e309e5b
2026-12-02 11:41:27 UTC  CROP  P13 P13_c01.jpg scan_box=1615,1417,1770,1540 size=700x555 on=G04
2026-12-02 11:41:27 UTC  CROP  P19 P19_c02.jpg scan_box=1326,2298,1481,2364 size=700x298
2026-12-02 11:53:18 UTC  APPLY-STOPPED  row P25: confidence is ''; write high, medium or low.
2026-12-02 11:54:07 UTC  APPLY  places=17 changed=15 page_sha256=5adbee700ac118bf03e0335808000bdcdf258240a9b803a2a1b547ea51ff7351 answers_sha256=38eec337cd1bf9ff1cd184a2a025f111cbf0118a68204e0ec921ed6e1d9378e0 unknown_commands=1
2026-12-02 11:54:07 UTC  DONE  all conditions hold
2026-12-02 11:55:50 UTC  DONE  all conditions hold
```
