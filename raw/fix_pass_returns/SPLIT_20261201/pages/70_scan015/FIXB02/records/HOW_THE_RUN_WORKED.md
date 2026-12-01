# How the run worked: FIXB02_70_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB02_70_015

Page: cote 70, scan 15. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:10:09 UTC  PLACES  places=31 pictures=8 his=0 placed_by_map=0
2026-12-01 15:06:52 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=22
2026-12-01 15:07:32 UTC  CROP  P01 P01_c01.jpg scan_box=469,110,731,187 size=700x206
2026-12-01 15:07:32 UTC  CROP  P01 P01_c02.jpg scan_box=467,184,1039,253 size=700x84
2026-12-01 15:07:32 UTC  CROP  P02 P02_c01.jpg scan_box=368,315,549,391 size=700x294
2026-12-01 15:07:32 UTC  CROP  P03 P03_c01.jpg scan_box=1294,312,1672,401 size=700x165
2026-12-01 15:07:32 UTC  CROP  P04 P04_c01.jpg scan_box=592,444,1271,533 size=700x92
2026-12-01 15:07:32 UTC  CROP  P06 P06_c01.jpg scan_box=236,633,453,692 size=700x190
2026-12-01 15:07:32 UTC  CROP  P07 P07_c01.jpg scan_box=471,591,959,674 size=700x119
2026-12-01 15:07:32 UTC  CROP  P08 P08_c01.jpg scan_box=539,661,958,732 size=700x119
2026-12-01 15:07:32 UTC  CROP  P09 P09_c01.jpg scan_box=223,809,382,878 size=700x304
2026-12-01 15:07:32 UTC  CROP  P11 P11_c01.jpg scan_box=857,771,962,848 size=700x513
2026-12-01 15:07:32 UTC  CROP  P12 P12_c01.jpg scan_box=348,888,631,970 size=700x203
2026-12-01 15:07:32 UTC  CROP  P13 P13_c01.jpg scan_box=692,1016,867,1071 size=700x220
2026-12-01 15:07:32 UTC  CROP  P13 P13_c02.jpg scan_box=698,1102,1373,1166 size=700x66
2026-12-01 15:07:32 UTC  CROP  P17 P17_c01.jpg scan_box=814,1324,1031,1409 size=700x274
2026-12-01 15:07:32 UTC  CROP  P19 P19_c01.jpg scan_box=1245,1517,1569,1600 size=700x179
2026-12-01 15:07:32 UTC  CROP  P19 P19_c02.jpg scan_box=267,1673,710,1725 size=700x82
2026-12-01 15:07:32 UTC  CROP  P21 P21_c01.jpg scan_box=272,1738,423,1795 size=700x264
2026-12-01 15:07:32 UTC  CROP  P22 P22_c01.jpg scan_box=931,1686,1406,1775 size=700x131
2026-12-01 15:07:32 UTC  CROP  P23 P23_c01.jpg scan_box=1274,1676,1383,1743 size=700x430
2026-12-01 15:07:32 UTC  CROP  P24 P24_c01.jpg scan_box=442,1803,540,1892 size=700x636
2026-12-01 15:07:33 UTC  CROP  P25 P25_c01.jpg scan_box=1472,1796,1629,1877 size=700x361
2026-12-01 15:07:33 UTC  CROP  P27 P27_c01.jpg scan_box=550,2036,712,2099 size=700x272
2026-12-01 15:07:33 UTC  CROP  P28 P28_c01.jpg scan_box=704,1962,955,2055 size=700x259
2026-12-01 15:07:33 UTC  CROP  P29 P29_c01.jpg scan_box=262,2085,690,2188 size=700x168
2026-12-01 15:07:33 UTC  CROP  P30 P30_c01.jpg scan_box=283,2265,579,2338 size=700x173
2026-12-01 15:07:33 UTC  CROP  P30 P30_c02.jpg scan_box=199,2135,847,2339 size=700x220 on=page.jpg
2026-12-01 15:07:33 UTC  CROP  P31 P31_c01.jpg scan_box=0,1117,336,1605 size=482x700 on=page.jpg
2026-12-01 15:08:29 UTC  READINGS  places=23 letters=38 seen_sha256=1302a0adf8f5b2f958546d6ea13dbf26ecdbeec9276ce8ac92580d9f802bdcf4
2026-12-01 15:08:43 UTC  CROP  P01 P01_c03.jpg scan_box=213,288,364,389 size=700x468
2026-12-01 15:08:43 UTC  CROP  P03 P03_c02.jpg scan_box=1296,324,1383,385 size=700x491
2026-12-01 15:08:43 UTC  CROP  P07 P07_c02.jpg scan_box=475,580,793,635 size=700x121
2026-12-01 15:08:43 UTC  CROP  P08 P08_c02.jpg scan_box=1050,652,1329,723 size=700x178
2026-12-01 15:08:43 UTC  CROP  P25 P25_c02.jpg scan_box=1220,1788,1517,1867 size=700x186
2026-12-01 15:08:43 UTC  CROP  P30 P30_c03.jpg scan_box=1258,2196,1661,2254 size=700x101
2026-12-01 15:08:43 UTC  CROP  P30 P30_c04.jpg scan_box=1367,2270,1661,2348 size=700x186
2026-12-01 15:08:43 UTC  CROP  P31 P31_c02.jpg scan_box=43,1169,280,1497 size=506x700 on=page.jpg
2026-12-01 15:10:09 UTC  APPLY  places=23 changed=10 page_sha256=31d403baad9dbd35e7f76312be0c4364bcf95892a85a29b5bcf4a9d0ac8ca9b2 answers_sha256=508dde975bc8ad8a70e37296daae6b8a2231235564cbfdf0e7b4bb108b013ea9 unknown_commands=0
2026-12-01 15:10:10 UTC  DONE  all conditions hold
2026-12-01 15:38:31 UTC  DONE  all conditions hold
```
