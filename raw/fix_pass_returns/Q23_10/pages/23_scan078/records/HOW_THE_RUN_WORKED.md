# How the run worked: Q23_10_23_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_10_23_078

Page: cote 23, scan 78. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:04:25 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=20
2026-12-02 12:06:31 UTC  CROP  P01 P01_c01.jpg scan_box=142,75,377,175 size=700x298
2026-12-02 12:06:32 UTC  CROP  P02 P02_c01.jpg scan_box=511,11,857,499 size=496x700 on=page.jpg
2026-12-02 12:06:32 UTC  CROP  P03 P03_c01.jpg scan_box=872,145,1250,436 size=700x539 on=page.jpg
2026-12-02 12:06:32 UTC  CROP  P04 P04_c01.jpg scan_box=543,900,1066,994 size=700x126 on=G03
2026-12-02 12:06:32 UTC  CROP  P05 P05_c01.jpg scan_box=531,969,1006,1072 size=700x152
2026-12-02 12:06:32 UTC  CROP  P08 P08_c01.jpg scan_box=607,1096,1144,1192 size=700x125
2026-12-02 12:06:32 UTC  CROP  P09 P09_c01.jpg scan_box=728,1205,929,1288 size=700x289
2026-12-02 12:06:33 UTC  CROP  P10 P10_c01.jpg scan_box=1101,1196,1223,1281 size=700x488
2026-12-02 12:06:33 UTC  CROP  P11 P11_c01.jpg scan_box=885,1291,1007,1348 size=700x327
2026-12-02 12:06:33 UTC  CROP  P12 P12_c01.jpg scan_box=906,1313,1336,1392 size=700x129
2026-12-02 12:06:33 UTC  CROP  P13 P13_c01.jpg scan_box=981,1366,1099,1452 size=700x510
2026-12-02 12:06:33 UTC  CROP  P15 P15_c01.jpg scan_box=1111,1586,1568,1703 size=700x179
2026-12-02 12:06:33 UTC  CROP  P16 P16_c01.jpg scan_box=1565,1603,1682,1698 size=700x568
2026-12-02 12:06:34 UTC  CROP  P17 P17_c01.jpg scan_box=1366,1689,1477,1796 size=700x675
2026-12-02 12:06:34 UTC  CROP  P18 P18_c01.jpg scan_box=769,1843,911,1948 size=700x518
2026-12-02 12:06:34 UTC  CROP  P19 P19_c01.jpg scan_box=952,1821,1295,1940 size=700x243
2026-12-02 12:06:34 UTC  CROP  P20 P20_c01.jpg scan_box=84,1313,538,1763 size=700x694
2026-12-02 12:08:04 UTC  CROP  P03 P03_c02.jpg scan_box=301,499,814,685 size=700x254
2026-12-02 12:08:04 UTC  CROP  P05 P05_c02.jpg scan_box=743,967,985,1029 size=700x179
2026-12-02 12:09:17 UTC  READINGS  places=17 letters=32 seen_sha256=55ac341140ba7fa348b67c17e2180e77a1d7971d400b7ce12258e4bf223f284c
2026-12-02 12:10:59 UTC  CROP  P20 P20_c02.jpg scan_box=472,1083,589,1355 size=301x700 on=G03
2026-12-02 12:13:49 UTC  APPLY  places=17 changed=8 page_sha256=594d362a808088ede8808b31b38b872e957ea927ef85d72c1672ccc27caf8a2c answers_sha256=83358e26352a0891f4a3afaab1f08a0a887213e6567a31fb742b4ef6020441a7 unknown_commands=0
2026-12-02 12:13:49 UTC  DONE  all conditions hold
2026-12-02 12:21:50 UTC  DONE  all conditions hold
```
