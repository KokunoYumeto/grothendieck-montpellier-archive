# How the run worked: FIXS15_34_125

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS15_34_125

Page: cote 34, scan 125. Written by tools/done.py from out/progress.log, 2026-12-01 15:20:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:02:35 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=28
2026-12-01 11:06:10 UTC  CROP  P04 P04_c01.jpg scan_box=1189,233,1272,328 size=612x700
2026-12-01 11:06:10 UTC  CROP  P05 P05_c01.jpg scan_box=1262,227,1443,278 size=700x197
2026-12-01 11:06:10 UTC  CROP  P07 P07_c01.jpg scan_box=832,335,1018,415 size=700x301
2026-12-01 11:06:10 UTC  CROP  P08 P08_c01.jpg scan_box=309,423,520,545 size=700x405
2026-12-01 11:06:10 UTC  CROP  P09 P09_c01.jpg scan_box=469,532,566,591 size=700x426
2026-12-01 11:06:10 UTC  CROP  P10 P10_c01.jpg scan_box=616,538,717,590 size=700x360
2026-12-01 11:06:10 UTC  CROP  P11 P11_c01.jpg scan_box=485,775,591,859 size=700x555
2026-12-01 11:06:10 UTC  CROP  P12 P12_c01.jpg scan_box=717,779,786,835 size=700x568
2026-12-01 11:06:10 UTC  CROP  P13 P13_c01.jpg scan_box=884,776,972,853 size=700x612
2026-12-01 11:06:10 UTC  CROP  P14 P14_c01.jpg scan_box=549,859,1037,968 size=700x156
2026-12-01 11:06:10 UTC  CROP  P14 P14_c02.jpg scan_box=1043,852,1479,985 size=700x214
2026-12-01 11:06:10 UTC  CROP  P16 P16_c01.jpg scan_box=619,1056,923,1153 size=700x223
2026-12-01 11:06:10 UTC  CROP  P16 P16_c02.jpg scan_box=915,1018,1409,1164 size=700x207
2026-12-01 11:06:10 UTC  CROP  P17 P17_c01.jpg scan_box=565,1165,963,1252 size=700x153
2026-12-01 11:06:10 UTC  CROP  P17 P17_c02.jpg scan_box=968,1161,1274,1281 size=700x275
2026-12-01 11:06:10 UTC  CROP  P17 P17_c03.jpg scan_box=1251,1163,1663,1261 size=700x167
2026-12-01 11:06:11 UTC  CROP  P18 P18_c01.jpg scan_box=1434,1257,1646,1344 size=700x287
2026-12-01 11:06:11 UTC  CROP  P19 P19_c01.jpg scan_box=1071,1352,1158,1428 size=700x611
2026-12-01 11:06:11 UTC  CROP  P20 P20_c01.jpg scan_box=1344,1342,1427,1408 size=700x557
2026-12-01 11:06:11 UTC  CROP  P21 P21_c01.jpg scan_box=319,1439,892,1534 size=700x116
2026-12-01 11:06:11 UTC  CROP  P22 P22_c01.jpg scan_box=1504,1423,1618,1501 size=700x479
2026-12-01 11:06:11 UTC  CROP  P23 P23_c01.jpg scan_box=533,1525,631,1584 size=700x421
2026-12-01 11:06:11 UTC  CROP  P25 P25_c01.jpg scan_box=351,1746,769,1815 size=700x116
2026-12-01 11:06:11 UTC  CROP  P26 P26_c01.jpg scan_box=975,1807,1110,1893 size=700x446
2026-12-01 11:06:11 UTC  CROP  P28 P28_c01.jpg scan_box=601,1913,1075,2014 size=700x149
2026-12-01 11:07:40 UTC  READINGS  places=28 letters=47 seen_sha256=794d64c284e43377b4e193a11c33ddacfd668f60a52d79aad639faf5ee12c1ae
2026-12-01 11:08:39 UTC  CROP  P14 P14_c03.jpg scan_box=962,805,1150,880 size=700x279
2026-12-01 11:08:39 UTC  CROP  P23 P23_c02.jpg scan_box=529,1525,631,1632 size=667x700
2026-12-01 11:08:40 UTC  CROP  P27 P27_c01.jpg scan_box=359,1900,544,1978 size=700x295
2026-12-01 11:08:40 UTC  CROP  P28 P28_c02.jpg scan_box=894,1916,1105,1974 size=700x192
2026-12-01 11:09:49 UTC  APPLY  places=28 changed=16 page_sha256=a6e864a4c2fec4bedf78d296c6205f6e8407efed6e4294e5413c5fe8c23118cc answers_sha256=f4d2b766b9d83e1caf6945d9720992b47346140f4dedea8477f78ec05a878b61 unknown_commands=0
2026-12-01 11:10:11 UTC  DONE  all conditions hold
2026-12-01 15:20:38 UTC  DONE  all conditions hold
```
