# How the run worked: P79_27_79_253

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_27_79_253

Page: cote 79, scan 253. Written by tools/done.py from out/progress.log, 2026-12-02 08:35:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:35:33 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=23
2026-12-01 18:36:34 UTC  CROP  P01 P01_c01.jpg scan_box=522,176,966,258 size=700x129
2026-12-01 18:36:35 UTC  CROP  P01 P01_c02.jpg scan_box=1313,199,1379,272 size=633x700
2026-12-01 18:36:36 UTC  CROP  P02 P02_c01.jpg scan_box=449,349,1153,460 size=700x110
2026-12-01 18:36:37 UTC  CROP  P03 P03_c01.jpg scan_box=1016,407,1298,538 size=700x325
2026-12-01 18:36:38 UTC  CROP  P03 P03_c02.jpg scan_box=1296,403,1477,506 size=700x398
2026-12-01 18:36:40 UTC  CROP  P04 P04_c01.jpg scan_box=586,585,666,650 size=700x569
2026-12-01 18:36:40 UTC  CROP  P11 P11_c01.jpg scan_box=895,911,1100,992 size=700x277
2026-12-01 18:36:42 UTC  CROP  P16 P16_c01.jpg scan_box=1136,1268,1555,1341 size=700x122
2026-12-01 18:36:44 UTC  CROP  P17 P17_c01.jpg scan_box=1099,1341,1363,1453 size=700x297
2026-12-01 18:36:45 UTC  CROP  P18 P18_c01.jpg scan_box=304,1501,637,1608 size=700x225
2026-12-01 18:36:47 UTC  CROP  P19 P19_c01.jpg scan_box=1090,1438,1237,1517 size=700x376
2026-12-01 18:36:48 UTC  CROP  P20 P20_c01.jpg scan_box=547,1570,859,1734 size=700x368
2026-12-01 18:36:50 UTC  CROP  P21 P21_c01.jpg scan_box=279,1739,344,1809 size=650x700
2026-12-01 18:36:52 UTC  CROP  P22 P22_c01.jpg scan_box=552,1880,940,1991 size=700x200
2026-12-01 18:36:53 UTC  CROP  P22 P22_c02.jpg scan_box=563,1972,879,2068 size=700x213
2026-12-01 18:36:55 UTC  CROP  P23 P23_c01.jpg scan_box=530,2151,882,2225 size=700x147
2026-12-01 18:36:57 UTC  CROP  P23 P23_c02.jpg scan_box=546,2226,886,2293 size=700x138
2026-12-01 18:38:10 UTC  READINGS  places=14 letters=27 seen_sha256=a2e36dc3e2fcfbe4d9482dab8007ee71a250a3843409432664905162aa8e983e
2026-12-01 18:39:18 UTC  CROP  P02 P02_c02.jpg scan_box=784,372,1079,515 size=700x339
2026-12-01 18:39:19 UTC  CROP  P03 P03_c03.jpg scan_box=1196,528,1282,575 size=700x383
2026-12-01 18:39:20 UTC  CROP  P23 P23_c03.jpg scan_box=532,2151,608,2224 size=700x672
2026-12-01 18:41:20 UTC  APPLY  places=14 changed=8 page_sha256=090ba822ec5e341520dff0357e5dcaaf53a0329b6d8fdc1c876d76f7a0eed200 answers_sha256=7e35cf5cff30d4db596b573b2adc26e8df3d2381533b2fdeafc08cd8cb0141b9 unknown_commands=0
2026-12-01 18:41:20 UTC  DONE  all conditions hold
2026-12-02 08:01:13 UTC  APPLY  places=14 changed=8 page_sha256=4d4b8f77477e5618cafae4f111201a24ea839fd5ff5a5298a4ee87cfa22ea356 answers_sha256=45cc41acc2a79918d805d164a830e09d109565cf1fa11d745ea8ef7ec65cbe9c unknown_commands=0
2026-12-02 08:01:13 UTC  DONE  all conditions hold
2026-12-02 08:35:58 UTC  DONE  all conditions hold
```
