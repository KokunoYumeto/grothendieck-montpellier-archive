# How the run worked: FIXA34_79_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA34_79_048

Page: cote 79, scan 48. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:15:19 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=10
2026-12-01 15:16:04 UTC  CROP  P01 P01_c01.jpg scan_box=798,245,1090,339 size=700x225
2026-12-01 15:16:04 UTC  CROP  P01 P01_c02.jpg scan_box=1212,346,1439,413 size=700x207
2026-12-01 15:16:04 UTC  CROP  P01 P01_c03.jpg scan_box=1305,244,1586,317 size=700x182
2026-12-01 15:16:04 UTC  CROP  P02 P02_c01.jpg scan_box=498,535,723,621 size=700x268
2026-12-01 15:16:04 UTC  CROP  P02 P02_c02.jpg scan_box=559,606,1074,707 size=700x137
2026-12-01 15:16:04 UTC  CROP  P03 P03_c01.jpg scan_box=1239,716,1447,810 size=700x316
2026-12-01 15:16:04 UTC  CROP  P04 P04_c01.jpg scan_box=508,806,761,920 size=700x315
2026-12-01 15:16:04 UTC  CROP  P05 P05_c01.jpg scan_box=616,1045,853,1199 size=700x455
2026-12-01 15:16:05 UTC  CROP  P05 P05_c02.jpg scan_box=1014,1027,1341,1152 size=700x268
2026-12-01 15:16:05 UTC  CROP  P05 P05_c03.jpg scan_box=1374,1016,1602,1140 size=700x381
2026-12-01 15:16:05 UTC  CROP  P06 P06_c01.jpg scan_box=632,1525,869,1643 size=700x349
2026-12-01 15:16:05 UTC  CROP  P06 P06_c02.jpg scan_box=904,1507,1248,1610 size=700x210
2026-12-01 15:16:05 UTC  CROP  P06 P06_c03.jpg scan_box=1261,1489,1668,1605 size=700x200
2026-12-01 15:16:05 UTC  CROP  P07 P07_c01.jpg scan_box=668,1761,1119,1851 size=700x140
2026-12-01 15:16:05 UTC  CROP  P08 P08_c01.jpg scan_box=308,1907,782,1986 size=700x117
2026-12-01 15:16:05 UTC  CROP  P09 P09_c01.jpg scan_box=549,1973,846,2074 size=700x238
2026-12-01 15:16:05 UTC  CROP  P09 P09_c02.jpg scan_box=874,2036,1070,2123 size=700x311
2026-12-01 15:16:05 UTC  CROP  P09 P09_c03.jpg scan_box=1118,1945,1353,2075 size=700x387
2026-12-01 15:16:05 UTC  CROP  P10 P10_c01.jpg scan_box=1119,2172,1254,2301 size=700x669
2026-12-01 15:16:05 UTC  CROP  P10 P10_c02.jpg scan_box=1284,2161,1632,2245 size=700x169
2026-12-01 15:16:05 UTC  CROP  P10 P10_c03.jpg scan_box=1310,2231,1656,2341 size=700x223
2026-12-01 15:16:06 UTC  CROP  P10 P10_c04.jpg scan_box=519,2267,864,2339 size=700x146
2026-12-01 15:16:06 UTC  CROP  P10 P10_c05.jpg scan_box=936,2286,1460,2355 size=700x92
2026-12-01 15:16:06 UTC  CROP  P11 P11_c01.jpg scan_box=24,2155,229,2301 size=700x499
2026-12-01 15:16:06 UTC  CROP  P11 P11_c02.jpg scan_box=72,2187,277,2337 size=700x512
2026-12-01 15:16:31 UTC  READINGS  places=11 letters=21 seen_sha256=f460a60dc61a8a6e721dad80c5e21158a04bd1d0a85e5aabdc377cf1ef8257e0
2026-12-01 15:16:45 UTC  CROP  P01 P01_c04.jpg scan_box=848,247,906,288 size=700x495
2026-12-01 15:16:45 UTC  CROP  P01 P01_c05.jpg scan_box=1341,243,1431,303 size=700x467
2026-12-01 15:16:45 UTC  CROP  P07 P07_c02.jpg scan_box=787,1750,1021,1841 size=700x272
2026-12-01 15:16:45 UTC  CROP  P09 P09_c04.jpg scan_box=732,1981,827,2050 size=700x508
2026-12-01 15:16:45 UTC  CROP  P10 P10_c06.jpg scan_box=1326,2216,1507,2295 size=700x306
2026-12-01 15:16:45 UTC  CROP  P10 P10_c07.jpg scan_box=522,2274,714,2338 size=700x233
2026-12-01 15:16:45 UTC  CROP  P10 P10_c08.jpg scan_box=1345,2283,1544,2342 size=700x208
2026-12-01 15:16:45 UTC  CROP  P11 P11_c03.jpg scan_box=64,2035,256,2195 size=700x583
2026-12-01 15:17:48 UTC  APPLY  places=11 changed=5 page_sha256=9b2e1864a14a7940b6a60cda2719da0af33b86044678494b4d7a15160ce184bb answers_sha256=ee0e86dba89ef065904a7e43eda866b3de9a5e9ee0a75ece72835fb0bf02d5a0 unknown_commands=0
2026-12-01 15:17:49 UTC  DONE  all conditions hold
2026-12-01 15:44:15 UTC  DONE  all conditions hold
```
