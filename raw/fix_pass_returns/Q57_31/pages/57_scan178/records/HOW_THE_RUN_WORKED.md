# How the run worked: Q57_31_57_178

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_31_57_178

Page: cote 57, scan 178. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:31 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=18
2026-12-03 15:25:33 UTC  CROP  P01 P01_c01.jpg scan_box=221,123,493,241 size=700x304
2026-12-03 15:25:33 UTC  CROP  P05 P05_c01.jpg scan_box=1415,512,1596,585 size=700x282
2026-12-03 15:25:33 UTC  CROP  P06 P06_c01.jpg scan_box=852,613,956,674 size=700x411
2026-12-03 15:25:33 UTC  CROP  P07 P07_c01.jpg scan_box=1253,888,1581,1002 size=700x243
2026-12-03 15:25:34 UTC  CROP  P08 P08_c01.jpg scan_box=670,1008,1002,1111 size=700x217
2026-12-03 15:25:34 UTC  CROP  P09 P09_c01.jpg scan_box=626,1117,801,1204 size=700x348
2026-12-03 15:25:34 UTC  CROP  P10 P10_c01.jpg scan_box=431,1358,759,1504 size=700x312
2026-12-03 15:25:35 UTC  CROP  P10 P10_c02.jpg scan_box=755,1356,1120,1502 size=700x280
2026-12-03 15:25:35 UTC  CROP  P11 P11_c01.jpg scan_box=844,1635,950,1708 size=700x482
2026-12-03 15:25:36 UTC  CROP  P12 P12_c01.jpg scan_box=1126,1642,1213,1715 size=700x587
2026-12-03 15:25:36 UTC  CROP  P14 P14_c01.jpg scan_box=475,1728,663,1804 size=700x283
2026-12-03 15:25:36 UTC  CROP  P15 P15_c01.jpg scan_box=952,1884,1307,1962 size=700x154
2026-12-03 15:25:36 UTC  CROP  P15 P15_c02.jpg scan_box=1288,1883,1664,1965 size=700x153
2026-12-03 15:25:37 UTC  CROP  P17 P17_c01.jpg scan_box=1391,2025,1510,2080 size=700x324
2026-12-03 15:25:37 UTC  CROP  P18 P18_c01.jpg scan_box=1074,2067,1428,2131 size=700x127
2026-12-03 15:25:37 UTC  CROP  P19 P19_c01.jpg scan_box=955,1849,1652,1998 size=700x150 on=page.jpg
2026-12-03 15:26:43 UTC  READINGS  places=15 letters=29 seen_sha256=81c6f05d48c8f1b38d9ffd682d9f2c3c1293c5092189c29996300002eba8ef81
2026-12-03 15:27:55 UTC  CROP  P19 P19_c02.jpg scan_box=1350,1883,1664,1965 size=700x183 on=G05
2026-12-03 15:27:56 UTC  CROP  X01 X01_c01.jpg scan_box=1120,514,1378,583 size=700x187 on=G01
2026-12-03 15:29:03 UTC  APPLY  places=15 changed=4 page_sha256=3463650578b22bd630f79bda21127d2e17403b6ee23e79a153f6a91d22917453 answers_sha256=1b4664fddf3035192c6bd34b5c62c578bf8b755490cd01a53aa2ea9715fb9ce6 unknown_commands=0
2026-12-03 15:29:03 UTC  DONE  all conditions hold
```
