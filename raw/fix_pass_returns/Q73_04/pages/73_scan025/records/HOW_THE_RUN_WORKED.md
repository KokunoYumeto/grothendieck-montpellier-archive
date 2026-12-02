# How the run worked: Q73_04_73_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_04_73_025

Page: cote 73, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:22:00 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=14
2026-12-02 09:23:42 UTC  CROP  P01 P01_c01.jpg scan_box=194,32,439,167 size=700x386
2026-12-02 09:23:42 UTC  CROP  P04 P04_c01.jpg scan_box=840,732,1080,811 size=700x230
2026-12-02 09:23:42 UTC  CROP  P04 P04_c02.jpg scan_box=733,883,1234,957 size=700x103
2026-12-02 09:23:42 UTC  CROP  P04 P04_c03.jpg scan_box=728,972,1270,1124 size=700x196
2026-12-02 09:23:42 UTC  CROP  P05 P05_c01.jpg scan_box=661,1220,1191,1299 size=700x104
2026-12-02 09:23:42 UTC  CROP  P05 P05_c02.jpg scan_box=841,1288,1612,1356 size=700x62
2026-12-02 09:23:43 UTC  CROP  P06 P06_c01.jpg scan_box=226,1339,570,1488 size=700x303
2026-12-02 09:23:43 UTC  CROP  P06 P06_c02.jpg scan_box=232,1721,530,1806 size=700x200
2026-12-02 09:23:43 UTC  CROP  P07 P07_c01.jpg scan_box=690,1798,1110,1870 size=700x120
2026-12-02 09:23:43 UTC  CROP  P07 P07_c02.jpg scan_box=347,1902,740,2039 size=700x244
2026-12-02 09:23:43 UTC  CROP  P08 P08_c01.jpg scan_box=1382,1951,1647,2030 size=700x209
2026-12-02 09:23:44 UTC  CROP  P09 P09_c01.jpg scan_box=191,2045,322,2108 size=700x337
2026-12-02 09:23:44 UTC  CROP  P10 P10_c01.jpg scan_box=264,2098,501,2170 size=700x213
2026-12-02 09:23:44 UTC  CROP  P10 P10_c02.jpg scan_box=694,2099,881,2161 size=700x232
2026-12-02 09:23:44 UTC  CROP  P11 P11_c01.jpg scan_box=715,2204,886,2271 size=700x274
2026-12-02 09:23:44 UTC  CROP  P13 P13_c01.jpg scan_box=1318,2204,1610,2287 size=700x199
2026-12-02 09:23:44 UTC  CROP  P14 P14_c01.jpg scan_box=298,2260,661,2342 size=700x158
2026-12-02 09:23:45 UTC  CROP  P14 P14_c02.jpg scan_box=613,2262,986,2343 size=700x152
2026-12-02 09:25:07 UTC  CROP  P14 P14_c03.jpg scan_box=312,2267,1059,2346 size=700x74 on=G05
2026-12-02 09:25:07 UTC  CROP  P06 P06_c03.jpg scan_box=341,1483,488,1643 size=643x700
2026-12-02 09:25:50 UTC  READINGS  places=12 letters=23 seen_sha256=28872ad7a532b376aca489873f64a3e873a6e872f49b1c5e566da1e82ac52b86
2026-12-02 09:30:31 UTC  APPLY  places=12 changed=7 page_sha256=22a3a11b2c9043281663bd6186db613f2523f75f8b9c2d1e603fc4662daf2d09 answers_sha256=debd3f8bd67fdd3ee610db97b48d84a0ca31e3f759923835beac577e3fbeab95 unknown_commands=0
2026-12-02 09:30:31 UTC  DONE  all conditions hold
2026-12-02 09:34:22 UTC  DONE  all conditions hold
```
