# How the run worked: Q14_10_14_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_10_14_032

Page: cote 14, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 10:15:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 10:03:16 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=27
2026-12-02 10:04:43 UTC  CROP  P02 P02_c01.jpg scan_box=578,238,1140,338 size=700x125
2026-12-02 10:04:43 UTC  CROP  P03 P03_c01.jpg scan_box=1200,249,1389,325 size=700x281
2026-12-02 10:04:43 UTC  CROP  P04 P04_c01.jpg scan_box=222,363,575,490 size=700x252
2026-12-02 10:04:43 UTC  CROP  P05 P05_c01.jpg scan_box=661,387,752,451 size=700x492
2026-12-02 10:04:43 UTC  CROP  P06 P06_c01.jpg scan_box=1277,376,1402,456 size=700x448
2026-12-02 10:04:44 UTC  CROP  P07 P07_c01.jpg scan_box=491,591,1019,687 size=700x127
2026-12-02 10:04:44 UTC  CROP  P08 P08_c01.jpg scan_box=1158,569,1250,646 size=700x586
2026-12-02 10:04:44 UTC  CROP  P09 P09_c01.jpg scan_box=1217,575,1351,661 size=700x449
2026-12-02 10:04:44 UTC  CROP  P10 P10_c01.jpg scan_box=1346,557,1680,730 size=700x363
2026-12-02 10:04:44 UTC  CROP  P12 P12_c01.jpg scan_box=240,1065,426,1166 size=700x380
2026-12-02 10:04:44 UTC  CROP  P14 P14_c01.jpg scan_box=396,1177,644,1280 size=700x291
2026-12-02 10:04:44 UTC  CROP  P17 P17_c01.jpg scan_box=1109,1235,1402,1303 size=700x162
2026-12-02 10:04:45 UTC  CROP  P18 P18_c01.jpg scan_box=622,1319,1431,1438 size=700x103
2026-12-02 10:04:45 UTC  CROP  P19 P19_c01.jpg scan_box=471,1444,995,1563 size=700x159
2026-12-02 10:04:45 UTC  CROP  P20 P20_c01.jpg scan_box=1277,1394,1648,1488 size=700x177
2026-12-02 10:04:45 UTC  CROP  P21 P21_c01.jpg scan_box=246,1539,582,1660 size=700x252
2026-12-02 10:04:45 UTC  CROP  P22 P22_c01.jpg scan_box=561,1575,860,1665 size=700x211
2026-12-02 10:04:45 UTC  CROP  P22 P22_c02.jpg scan_box=586,1641,1123,1754 size=700x147
2026-12-02 10:04:45 UTC  CROP  P23 P23_c01.jpg scan_box=1157,1637,1649,1740 size=700x147
2026-12-02 10:04:46 UTC  CROP  P25 P25_c01.jpg scan_box=250,1825,798,1929 size=700x133 on=G05
2026-12-02 10:04:46 UTC  CROP  P26 P26_c01.jpg scan_box=555,1886,857,1986 size=700x232
2026-12-02 10:04:46 UTC  CROP  P26 P26_c02.jpg scan_box=843,1854,1174,2050 size=700x415
2026-12-02 10:04:46 UTC  CROP  P27 P27_c01.jpg scan_box=471,2025,764,2114 size=700x213
2026-12-02 10:07:02 UTC  CROP  P02 P02_c02.jpg scan_box=865,240,1004,337 size=700x488
2026-12-02 10:07:02 UTC  CROP  P18 P18_c02.jpg scan_box=629,1372,786,1436 size=700x285
2026-12-02 10:07:36 UTC  READINGS  places=22 letters=42 seen_sha256=82cd6b570466777a3c908a515805154f5dff59d365525ab369226c57c1debfae
2026-12-02 10:11:04 UTC  CROP  P29 P29_c01.jpg scan_box=315,454,649,612 size=700x331 on=G01
2026-12-02 10:13:13 UTC  APPLY  places=22 changed=14 page_sha256=698f67f6a7950ffa1c4ea5b41498aa40547861eff32170604f556f9d95de216b answers_sha256=0bbfb59ae7bc0a15203534989ce03f1ef00b04f4237d90bef85e0cff36eb8d23 unknown_commands=0
2026-12-02 10:13:13 UTC  DONE  all conditions hold
2026-12-02 10:15:23 UTC  DONE  all conditions hold
```
