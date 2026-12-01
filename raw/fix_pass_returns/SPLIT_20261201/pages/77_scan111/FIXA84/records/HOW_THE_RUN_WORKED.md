# How the run worked: FIXA84_77_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA84_77_111

Page: cote 77, scan 111. Written by tools/done.py from out/progress.log, 2026-12-01 15:32:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:20:06 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=12
2026-12-01 15:20:31 UTC  CROP  P01 P01_c01.jpg scan_box=893,42,1035,164 size=700x601
2026-12-01 15:20:31 UTC  CROP  P02 P02_c01.jpg scan_box=1465,70,1648,142 size=700x275
2026-12-01 15:20:31 UTC  CROP  P03 P03_c01.jpg scan_box=651,267,870,409 size=700x454
2026-12-01 15:20:31 UTC  CROP  P03 P03_c02.jpg scan_box=909,267,1258,407 size=700x281
2026-12-01 15:20:31 UTC  CROP  P07 P07_c01.jpg scan_box=563,678,805,819 size=700x408
2026-12-01 15:20:31 UTC  CROP  P07 P07_c02.jpg scan_box=864,678,1241,810 size=700x245
2026-12-01 15:20:31 UTC  CROP  P08 P08_c01.jpg scan_box=1431,804,1667,906 size=700x303
2026-12-01 15:20:31 UTC  CROP  P08 P08_c02.jpg scan_box=290,967,594,1099 size=700x304
2026-12-01 15:20:49 UTC  CROP  P09 P09_c01.jpg scan_box=737,940,1186,1053 size=700x176
2026-12-01 15:20:49 UTC  CROP  P09 P09_c02.jpg scan_box=1042,914,1294,1029 size=700x319
2026-12-01 15:20:49 UTC  CROP  P11 P11_c01.jpg scan_box=534,1061,1030,1173 size=700x158
2026-12-01 15:20:49 UTC  CROP  P12 P12_c01.jpg scan_box=547,1311,699,1381 size=700x322
2026-12-01 15:20:49 UTC  CROP  P12 P12_c02.jpg scan_box=772,1252,1015,1345 size=700x268
2026-12-01 15:20:49 UTC  CROP  P12 P12_c03.jpg scan_box=1006,1229,1425,1336 size=700x179
2026-12-01 15:20:49 UTC  CROP  P15 P15_c01.jpg scan_box=322,1826,557,2010 size=700x548
2026-12-01 15:20:49 UTC  CROP  P16 P16_c01.jpg scan_box=1321,1957,1653,2089 size=700x278
2026-12-01 15:21:06 UTC  CROP  P17 P17_c01.jpg scan_box=975,2058,1160,2178 size=700x454
2026-12-01 15:21:06 UTC  CROP  P17 P17_c02.jpg scan_box=1174,2067,1345,2188 size=700x495
2026-12-01 15:21:06 UTC  CROP  P18 P18_c01.jpg scan_box=679,2203,853,2320 size=700x471
2026-12-01 15:21:06 UTC  CROP  P18 P18_c02.jpg scan_box=855,2191,1080,2287 size=700x299
2026-12-01 15:21:06 UTC  CROP  P18 P18_c03.jpg scan_box=1220,2202,1427,2304 size=700x345
2026-12-01 15:21:06 UTC  CROP  P18 P18_c04.jpg scan_box=1434,2186,1664,2292 size=700x323
2026-12-01 15:21:06 UTC  CROP  P08 P08_c03.jpg scan_box=1452,806,1521,873 size=700x680
2026-12-01 15:21:06 UTC  CROP  P07 P07_c03.jpg scan_box=555,696,757,811 size=700x399
2026-12-01 15:21:30 UTC  CROP  P15 P15_c02.jpg scan_box=368,1758,561,1910 size=700x551
2026-12-01 15:21:30 UTC  CROP  P12 P12_c04.jpg scan_box=988,1246,1189,1344 size=700x341
2026-12-01 15:21:30 UTC  CROP  P03 P03_c03.jpg scan_box=751,257,870,333 size=700x447
2026-12-01 15:21:30 UTC  CROP  P11 P11_c02.jpg scan_box=697,1061,1055,1167 size=700x207
2026-12-01 15:21:30 UTC  CROP  P18 P18_c05.jpg scan_box=1415,2187,1517,2285 size=700x673
2026-12-01 15:21:30 UTC  CROP  P08 P08_c04.jpg scan_box=319,981,431,1068 size=700x544
2026-12-01 15:21:57 UTC  READINGS  places=12 letters=17 seen_sha256=557df7a6c4acbabac072a218b1280e5301f10fb7ecd10ca835c3df21197039e5
2026-12-01 15:22:43 UTC  CROP  P09 P09_c03.jpg scan_box=751,915,1280,1043 size=700x169
2026-12-01 15:22:43 UTC  CROP  P08 P08_c05.jpg scan_box=1436,804,1672,891 size=700x258
2026-12-01 15:22:43 UTC  CROP  P16 P16_c02.jpg scan_box=1483,1952,1650,2057 size=700x440
2026-12-01 15:22:43 UTC  CROP  P18 P18_c06.jpg scan_box=1382,2176,1661,2304 size=700x321
2026-12-01 15:23:53 UTC  APPLY  places=12 changed=2 page_sha256=d6e325102de0af90bfb8c4971997723ef45f1c1b01b7606146eda1058d3af679 answers_sha256=963a699ef28d35d02c80e47d1e51b911c53a0caedb51cf41ba23a066b78a3df8 unknown_commands=0
2026-12-01 15:24:07 UTC  DONE  all conditions hold
2026-12-01 15:32:31 UTC  DONE  all conditions hold
```
