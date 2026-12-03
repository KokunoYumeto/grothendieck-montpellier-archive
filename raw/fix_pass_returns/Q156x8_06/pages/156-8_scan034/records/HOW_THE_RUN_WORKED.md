# How the run worked: Q156x8_06_156-8_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_06_156-8_034

Page: cote 156-8, scan 34. Written by tools/done.py from out/progress.log, 2026-12-03 09:25:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:11:40 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=21
2026-12-03 09:13:32 UTC  CROP  P02 P02_c01.jpg scan_box=1329,262,1630,330 size=700x158
2026-12-03 09:13:32 UTC  CROP  P03 P03_c01.jpg scan_box=1034,367,1271,450 size=700x245
2026-12-03 09:13:33 UTC  CROP  P05 P05_c01.jpg scan_box=1329,480,1500,549 size=700x282
2026-12-03 09:13:33 UTC  CROP  P06 P06_c01.jpg scan_box=643,564,760,657 size=700x556
2026-12-03 09:13:33 UTC  CROP  P06 P06_c02.jpg scan_box=1245,541,1375,642 size=700x544
2026-12-03 09:13:33 UTC  CROP  P08 P08_c01.jpg scan_box=565,745,1167,899 size=700x179
2026-12-03 09:13:33 UTC  CROP  P09 P09_c01.jpg scan_box=399,993,596,1073 size=700x284
2026-12-03 09:13:33 UTC  CROP  P09 P09_c02.jpg scan_box=730,1036,1006,1127 size=700x231
2026-12-03 09:13:33 UTC  CROP  P10 P10_c01.jpg scan_box=1350,1090,1551,1169 size=700x275
2026-12-03 09:13:33 UTC  CROP  P11 P11_c01.jpg scan_box=592,1237,1020,1338 size=700x165
2026-12-03 09:13:34 UTC  CROP  P11 P11_c02.jpg scan_box=1012,1260,1565,1410 size=700x190
2026-12-03 09:13:34 UTC  CROP  P12 P12_c01.jpg scan_box=1337,1310,1577,1405 size=700x277
2026-12-03 09:13:34 UTC  CROP  P13 P13_c01.jpg scan_box=1174,1427,1473,1512 size=700x199 on=G05
2026-12-03 09:13:34 UTC  CROP  P14 P14_c01.jpg scan_box=337,1563,688,1658 size=700x189 on=G05
2026-12-03 09:13:34 UTC  CROP  P15 P15_c01.jpg scan_box=375,1700,640,1771 size=700x188
2026-12-03 09:13:34 UTC  CROP  P16 P16_c01.jpg scan_box=487,1800,757,1891 size=700x236
2026-12-03 09:13:34 UTC  CROP  P17 P17_c01.jpg scan_box=1326,1730,1631,1828 size=700x225
2026-12-03 09:13:35 UTC  CROP  P18 P18_c01.jpg scan_box=1403,1829,1635,1928 size=700x299
2026-12-03 09:13:35 UTC  CROP  P19 P19_c01.jpg scan_box=776,1935,1341,2036 size=700x125
2026-12-03 09:13:35 UTC  CROP  P20 P20_c01.jpg scan_box=620,2130,1139,2225 size=700x128
2026-12-03 09:13:35 UTC  CROP  P21 P21_c01.jpg scan_box=667,2185,1068,2341 size=700x272
2026-12-03 09:13:35 UTC  CROP  P22 P22_c01.jpg scan_box=7,601,430,1144 size=545x700 on=page.jpg
2026-12-03 09:13:35 UTC  CROP  P22 P22_c02.jpg scan_box=3,960,430,1411 size=663x700 on=page.jpg
2026-12-03 09:13:35 UTC  CROP  P23 P23_c01.jpg scan_box=0,1131,446,1725 size=526x700 on=page.jpg
2026-12-03 09:13:36 UTC  CROP  P24 P24_c01.jpg scan_box=0,1454,542,2008 size=685x700 on=page.jpg
2026-12-03 09:13:36 UTC  CROP  P24 P24_c02.jpg scan_box=0,1777,498,2303 size=663x700 on=page.jpg
2026-12-03 09:15:20 UTC  CROP  P22 P22_c03.jpg scan_box=215,402,621,980 size=492x700 on=page.jpg
2026-12-03 09:15:20 UTC  CROP  P24 P24_c03.jpg scan_box=191,1398,598,1941 size=525x700 on=page.jpg
2026-12-03 09:18:12 UTC  READINGS  places=23 letters=44 seen_sha256=49183a318006ca689f6eec14011982d84517ea957e0088f696de72232f117903
2026-12-03 09:22:45 UTC  APPLY  places=23 changed=13 page_sha256=f94502c48ae87a4d646c811db8262ce233c1ef36c315ed21a826f09ae3e31d9d answers_sha256=3f5b80d45ec6c2403e4b66f5b068534191a59a4069ae36e213662d437eee9b36 unknown_commands=0
2026-12-03 09:22:45 UTC  DONE  all conditions hold
2026-12-03 09:25:13 UTC  DONE  all conditions hold
```
