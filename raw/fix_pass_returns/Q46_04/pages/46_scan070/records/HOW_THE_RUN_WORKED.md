# How the run worked: Q46_04_46_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_04_46_070

Page: cote 46, scan 70. Written by tools/done.py from out/progress.log, 2026-12-03 12:01:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:56:12 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=29
2026-12-03 11:57:11 UTC  CROP  P02 P02_c01.jpg scan_box=723,127,1026,208 size=700x187
2026-12-03 11:57:11 UTC  CROP  P03 P03_c01.jpg scan_box=1216,131,1444,214 size=700x255
2026-12-03 11:57:11 UTC  CROP  P04 P04_c01.jpg scan_box=1157,110,1601,275 size=700x260 on=page.jpg
2026-12-03 11:57:12 UTC  CROP  P05 P05_c01.jpg scan_box=254,211,408,287 size=700x345
2026-12-03 11:57:12 UTC  CROP  P06 P06_c01.jpg scan_box=517,283,1165,358 size=700x81
2026-12-03 11:57:12 UTC  CROP  P06 P06_c02.jpg scan_box=727,362,1002,469 size=700x272
2026-12-03 11:57:12 UTC  CROP  P07 P07_c01.jpg scan_box=893,468,1474,553 size=700x102
2026-12-03 11:57:12 UTC  CROP  P08 P08_c01.jpg scan_box=323,670,593,755 size=700x220
2026-12-03 11:57:12 UTC  CROP  P10 P10_c01.jpg scan_box=332,846,635,923 size=700x178
2026-12-03 11:57:12 UTC  CROP  P10 P10_c02.jpg scan_box=693,844,931,928 size=700x247
2026-12-03 11:57:13 UTC  CROP  P11 P11_c01.jpg scan_box=989,965,1374,1053 size=700x160
2026-12-03 11:57:13 UTC  CROP  P12 P12_c01.jpg scan_box=723,1072,961,1154 size=700x241
2026-12-03 11:57:13 UTC  CROP  P13 P13_c01.jpg scan_box=1008,1070,1302,1162 size=700x219
2026-12-03 11:57:13 UTC  CROP  P15 P15_c01.jpg scan_box=1219,1185,1338,1253 size=700x400
2026-12-03 11:57:13 UTC  CROP  P16 P16_c01.jpg scan_box=515,1263,1161,1351 size=700x95
2026-12-03 11:58:02 UTC  CROP  P15 P15_c02.jpg scan_box=1229,1169,1373,1269 size=700x486
2026-12-03 11:58:02 UTC  CROP  P21 P21_c01.jpg scan_box=876,1661,1310,1779 size=700x190
2026-12-03 11:58:02 UTC  CROP  P22 P22_c01.jpg scan_box=1314,1676,1443,1756 size=700x434
2026-12-03 11:58:02 UTC  CROP  P23 P23_c01.jpg scan_box=389,1767,537,1847 size=700x378
2026-12-03 11:58:02 UTC  CROP  P25 P25_c01.jpg scan_box=712,1887,983,2016 size=700x333
2026-12-03 11:58:02 UTC  CROP  P25 P25_c02.jpg scan_box=1051,1883,1487,2007 size=700x199
2026-12-03 11:58:03 UTC  CROP  P27 P27_c01.jpg scan_box=1107,1959,1426,2058 size=700x217
2026-12-03 11:58:03 UTC  CROP  P29 P29_c01.jpg scan_box=423,2045,1017,2128 size=700x98
2026-12-03 11:58:03 UTC  CROP  P30 P30_c01.jpg scan_box=60,1309,347,1638 size=611x700
2026-12-03 11:58:03 UTC  CROP  P11 P11_c02.jpg scan_box=1045,844,1239,942 size=700x354
2026-12-03 11:58:03 UTC  CROP  P19 P19_c01.jpg scan_box=357,1569,627,1655 size=700x223
2026-12-03 11:58:43 UTC  READINGS  places=21 letters=39 seen_sha256=6994d89e536c3244dfc047b253e0f427e3006848f45e5baeb1cf01f2b6cd577e
2026-12-03 12:01:15 UTC  APPLY  places=21 changed=12 page_sha256=f712205b209a396163eba8e2bfa3ce7d8754f5eeab97bcde7cb353a7774e7e9e answers_sha256=f87647cf3b4da7ad6e211963b664c662f3ab7d610a907d668bb0137c73aaa4e1 unknown_commands=0
2026-12-03 12:01:15 UTC  DONE  all conditions hold
```
