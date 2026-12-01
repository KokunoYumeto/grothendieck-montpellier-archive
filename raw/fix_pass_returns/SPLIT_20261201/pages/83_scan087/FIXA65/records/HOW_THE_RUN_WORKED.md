# How the run worked: FIXA65_83_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA65_83_087

Page: cote 83, scan 87. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:32:49 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=12
2026-12-01 15:33:07 UTC  CROP  P02 P02_c01.jpg scan_box=480,263,723,384 size=700x349 on=G01
2026-12-01 15:33:07 UTC  CROP  P02 P02_c02.jpg scan_box=710,261,1025,371 size=700x244 on=G01
2026-12-01 15:33:07 UTC  CROP  P02 P02_c03.jpg scan_box=1023,259,1342,396 size=700x301 on=G01
2026-12-01 15:33:07 UTC  CROP  P03 P03_c01.jpg scan_box=667,476,858,575 size=700x363 on=G02
2026-12-01 15:33:07 UTC  CROP  P03 P03_c02.jpg scan_box=869,478,1138,572 size=700x245 on=G02
2026-12-01 15:33:07 UTC  CROP  P07 P07_c01.jpg scan_box=490,690,669,772 size=700x321 on=G03
2026-12-01 15:33:07 UTC  CROP  P09 P09_c01.jpg scan_box=1379,642,1635,787 size=700x396 on=G03
2026-12-01 15:33:08 UTC  CROP  P10 P10_c01.jpg scan_box=658,772,1104,892 size=700x188 on=G03
2026-12-01 15:33:08 UTC  CROP  P10 P10_c02.jpg scan_box=938,819,1060,883 size=700x367 on=G03
2026-12-01 15:33:08 UTC  CROP  P11 P11_c01.jpg scan_box=957,989,1499,1106 size=700x151 on=G03
2026-12-01 15:33:08 UTC  CROP  P12 P12_c01.jpg scan_box=481,1111,708,1222 size=700x342 on=G03
2026-12-01 15:33:08 UTC  CROP  P15 P15_c01.jpg scan_box=259,1352,601,1466 size=700x233 on=G04
2026-12-01 15:33:08 UTC  CROP  P18 P18_c01.jpg scan_box=426,1667,698,1787 size=700x309 on=G05
2026-12-01 15:33:08 UTC  CROP  P19 P19_c01.jpg scan_box=494,1751,821,1886 size=700x289 on=G05
2026-12-01 15:33:08 UTC  CROP  P21 P21_c01.jpg scan_box=1364,1768,1642,1867 size=700x249 on=G05
2026-12-01 15:33:08 UTC  CROP  P22 P22_c01.jpg scan_box=787,1997,1079,2109 size=700x268 on=G05
2026-12-01 15:33:08 UTC  CROP  P22 P22_c02.jpg scan_box=1221,1986,1661,2092 size=700x169 on=G05
2026-12-01 15:33:35 UTC  CROP  P02 P02_c04.jpg scan_box=905,297,1012,356 size=700x386 on=G01
2026-12-01 15:33:35 UTC  CROP  P02 P02_c05.jpg scan_box=1048,331,1338,392 size=700x147 on=G01
2026-12-01 15:33:35 UTC  CROP  P03 P03_c03.jpg scan_box=697,483,788,569 size=700x662 on=G02
2026-12-01 15:33:35 UTC  CROP  P15 P15_c02.jpg scan_box=277,1362,406,1453 size=700x494 on=G04
2026-12-01 15:33:36 UTC  CROP  P15 P15_c03.jpg scan_box=437,1364,591,1437 size=700x332 on=G04
2026-12-01 15:33:36 UTC  CROP  P18 P18_c02.jpg scan_box=567,1690,788,1783 size=700x295 on=G05
2026-12-01 15:33:36 UTC  CROP  P21 P21_c02.jpg scan_box=1414,1800,1513,1837 size=700x262 on=G05
2026-12-01 15:33:36 UTC  CROP  P22 P22_c03.jpg scan_box=876,2002,979,2119 size=616x700 on=G05
2026-12-01 15:33:36 UTC  CROP  P22 P22_c04.jpg scan_box=19,1809,1644,2005 size=700x84 on=page.jpg
2026-12-01 15:34:03 UTC  READINGS  places=12 letters=21 seen_sha256=19771ecba7926f56220b3774c878dccea101d76330f5e5f89da25b6798c6b746
2026-12-01 15:34:39 UTC  CROP  P02 P02_c06.jpg scan_box=255,249,367,329 size=700x500 on=G01
2026-12-01 15:34:39 UTC  CROP  P02 P02_c07.jpg scan_box=720,267,896,358 size=700x362 on=G01
2026-12-01 15:34:39 UTC  CROP  P11 P11_c02.jpg scan_box=264,1129,449,1220 size=700x344 on=G03
2026-12-01 15:34:39 UTC  CROP  P22 P22_c05.jpg scan_box=207,2001,323,2149 size=549x700 on=page.jpg
2026-12-01 15:34:39 UTC  CROP  P22 P22_c06.jpg scan_box=271,2180,1361,2344 size=700x105 on=page.jpg
2026-12-01 15:36:25 UTC  APPLY  places=12 changed=3 page_sha256=be51f6db581336a4a9c6a1adb9061edcc270ac6eba52bac641320e0d938fedaf answers_sha256=1666d7d763cbcaefbc5823736189519b27e68b139d4eeec343366ff9795d51a8 unknown_commands=0
2026-12-01 15:36:26 UTC  DONE  all conditions hold
2026-12-01 15:38:54 UTC  DONE  all conditions hold
```
