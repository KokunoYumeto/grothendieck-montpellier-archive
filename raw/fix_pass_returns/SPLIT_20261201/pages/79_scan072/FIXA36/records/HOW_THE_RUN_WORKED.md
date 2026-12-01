# How the run worked: FIXA36_79_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA36_79_072

Page: cote 79, scan 72. Written by tools/done.py from out/progress.log, 2026-12-01 15:40:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:34:22 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=10
2026-12-01 15:34:55 UTC  CROP  P01 P01_c01.jpg scan_box=278,70,382,161 size=700x612 on=G01
2026-12-01 15:34:55 UTC  CROP  P03 P03_c01.jpg scan_box=994,402,1329,466 size=700x134 on=G02
2026-12-01 15:34:55 UTC  CROP  P03 P03_c02.jpg scan_box=1308,397,1663,499 size=700x201 on=G02
2026-12-01 15:34:55 UTC  CROP  P05 P05_c01.jpg scan_box=1361,462,1472,568 size=700x668 on=G02
2026-12-01 15:34:55 UTC  CROP  P06 P06_c01.jpg scan_box=1416,502,1563,582 size=700x381 on=G02
2026-12-01 15:34:55 UTC  CROP  P06 P06_c02.jpg scan_box=1547,509,1662,581 size=700x438 on=G02
2026-12-01 15:34:55 UTC  CROP  P08 P08_c01.jpg scan_box=1353,673,1471,746 size=700x433 on=G03
2026-12-01 15:34:56 UTC  CROP  P08 P08_c02.jpg scan_box=1459,680,1560,740 size=700x416 on=G03
2026-12-01 15:34:56 UTC  CROP  P12 P12_c01.jpg scan_box=1055,967,1248,1055 size=700x319 on=G04
2026-12-01 15:34:56 UTC  CROP  P12 P12_c02.jpg scan_box=1238,967,1335,1039 size=700x520 on=G04
2026-12-01 15:34:56 UTC  CROP  P14 P14_c01.jpg scan_box=506,1536,586,1573 size=700x324 on=G05
2026-12-01 15:34:56 UTC  CROP  P15 P15_c01.jpg scan_box=1187,1778,1382,1852 size=700x266 on=G06
2026-12-01 15:34:56 UTC  CROP  P15 P15_c02.jpg scan_box=1381,1769,1623,1852 size=700x240 on=G06
2026-12-01 15:34:56 UTC  CROP  P16 P16_c01.jpg scan_box=567,1950,690,2056 size=700x603 on=G06
2026-12-01 15:34:56 UTC  CROP  P16 P16_c02.jpg scan_box=727,1936,845,2033 size=700x575 on=G06
2026-12-01 15:34:56 UTC  CROP  P16 P16_c03.jpg scan_box=867,1940,1095,2040 size=700x307 on=G06
2026-12-01 15:34:56 UTC  CROP  P16 P16_c04.jpg scan_box=1091,1941,1280,2045 size=700x385 on=G06
2026-12-01 15:34:56 UTC  CROP  P16 P16_c05.jpg scan_box=1273,1930,1662,2045 size=700x207 on=G06
2026-12-01 15:34:57 UTC  CROP  P16 P16_c06.jpg scan_box=566,2054,709,2159 size=700x514 on=G06
2026-12-01 15:34:57 UTC  CROP  P16 P16_c07.jpg scan_box=702,2053,851,2163 size=700x517 on=G06
2026-12-01 15:34:57 UTC  CROP  P16 P16_c08.jpg scan_box=819,2049,1058,2159 size=700x322 on=G06
2026-12-01 15:34:57 UTC  CROP  P16 P16_c09.jpg scan_box=1049,2041,1185,2158 size=700x602 on=G06
2026-12-01 15:34:57 UTC  CROP  P16 P16_c10.jpg scan_box=1185,2042,1441,2107 size=700x178 on=G06
2026-12-01 15:34:57 UTC  CROP  P16 P16_c11.jpg scan_box=1204,2098,1518,2164 size=700x147 on=G06
2026-12-01 15:34:57 UTC  CROP  P16 P16_c12.jpg scan_box=1501,2082,1672,2172 size=700x368 on=G06
2026-12-01 15:34:57 UTC  CROP  P17 P17_c01.jpg scan_box=557,2174,665,2273 size=700x642 on=G06
2026-12-01 15:34:57 UTC  CROP  P17 P17_c02.jpg scan_box=697,2168,885,2259 size=700x339 on=G06
2026-12-01 15:34:57 UTC  CROP  P17 P17_c03.jpg scan_box=934,2176,1040,2265 size=700x588 on=G06
2026-12-01 15:34:57 UTC  CROP  P17 P17_c04.jpg scan_box=1072,2160,1264,2247 size=700x317 on=G06
2026-12-01 15:34:57 UTC  CROP  P17 P17_c05.jpg scan_box=1264,2159,1399,2249 size=700x467 on=G06
2026-12-01 15:36:20 UTC  READINGS  places=10 letters=17 seen_sha256=a5a2596ae8bb2f27f4ebeb7daed0390960b111f30fc40ab96a9829b12e35244b
2026-12-01 15:38:28 UTC  APPLY  places=10 changed=9 page_sha256=a6c6d7c6021de15691061abb3c994713ab4e13ab2e347e5115232d1864210382 answers_sha256=105419d37bf7de6100f37361e42afee420ad19aec8edb2271b71b960a9797923 unknown_commands=0
2026-12-01 15:38:29 UTC  DONE  all conditions hold
2026-12-01 15:40:24 UTC  DONE  all conditions hold
```
