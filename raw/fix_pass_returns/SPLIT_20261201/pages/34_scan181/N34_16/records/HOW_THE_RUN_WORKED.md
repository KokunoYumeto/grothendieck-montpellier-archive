# How the run worked: N34_16_34_181

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_16_34_181

Page: cote 34, scan 181. Written by tools/done.py from out/progress.log, 2026-12-01 18:26:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 17:55:30 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=19
2026-12-01 17:56:03 UTC  CROP  P06 P06_c01.jpg scan_box=391,246,657,324 size=700x205
2026-12-01 17:56:03 UTC  CROP  P07 P07_c01.jpg scan_box=661,200,738,259 size=700x536
2026-12-01 17:56:03 UTC  CROP  P08 P08_c01.jpg scan_box=940,248,1042,314 size=700x453
2026-12-01 17:56:03 UTC  CROP  P13 P13_c01.jpg scan_box=687,590,802,645 size=700x335
2026-12-01 17:56:04 UTC  CROP  P18 P18_c01.jpg scan_box=456,785,709,875 size=700x249
2026-12-01 17:56:04 UTC  CROP  P20 P20_c01.jpg scan_box=539,863,1022,946 size=700x120
2026-12-01 17:56:04 UTC  CROP  P20 P20_c02.jpg scan_box=1054,840,1371,925 size=700x188
2026-12-01 17:56:04 UTC  CROP  P21 P21_c01.jpg scan_box=293,982,451,1067 size=700x377
2026-12-01 17:56:04 UTC  CROP  P22 P22_c01.jpg scan_box=491,1037,1020,1156 size=700x157
2026-12-01 17:56:04 UTC  CROP  P25 P25_c01.jpg scan_box=609,1361,1038,1463 size=700x166
2026-12-01 17:56:05 UTC  CROP  P25 P25_c02.jpg scan_box=535,1278,1096,1363 size=700x106
2026-12-01 17:56:05 UTC  CROP  P26 P26_c01.jpg scan_box=425,1492,507,1560 size=700x580
2026-12-01 17:56:05 UTC  CROP  P27 P27_c01.jpg scan_box=1236,1369,1431,1497 size=700x459
2026-12-01 17:56:05 UTC  CROP  P32 P32_c01.jpg scan_box=883,1683,1098,1753 size=700x228
2026-12-01 17:56:05 UTC  CROP  P35 P35_c01.jpg scan_box=1109,1736,1378,1847 size=700x289
2026-12-01 17:56:06 UTC  CROP  P36 P36_c01.jpg scan_box=641,1833,944,1945 size=700x259
2026-12-01 17:56:55 UTC  CROP  P07 P07_c02.jpg scan_box=578,191,747,258 size=700x278
2026-12-01 17:56:55 UTC  CROP  P27 P27_c02.jpg scan_box=1349,1366,1405,1424 size=676x700
2026-12-01 17:56:56 UTC  CROP  P35 P35_c02.jpg scan_box=1248,1747,1347,1856 size=636x700
2026-12-01 17:57:44 UTC  READINGS  places=14 letters=28 seen_sha256=c81b3438b15dd85fc67e4f90f5c50f16ffbe7371d00d95fe10c0151cdfb283b1
2026-12-01 17:59:55 UTC  APPLY  places=14 changed=11 page_sha256=768964bf06aad2b93559e71ae68a2b90c6b10cfa74b86ff6eb0881de0a84dd5f answers_sha256=ea81e9e12f7361fa780b7e22c7d7642aaca85df9313bbfed69b52601581ed9bc unknown_commands=0
2026-12-01 17:59:55 UTC  DONE  all conditions hold
2026-12-01 18:26:20 UTC  DONE  all conditions hold
```
