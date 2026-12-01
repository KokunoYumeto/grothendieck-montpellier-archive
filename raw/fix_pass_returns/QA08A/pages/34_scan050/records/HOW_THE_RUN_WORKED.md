# How the run worked: QA08A_34_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA08A_34_050

Page: cote 34, scan 50. Written by tools/done.py from out/progress.log, 2026-12-01 13:02:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 10 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SKELETON | 7 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 18 |
| low | 9 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 12:46:05 UTC  PLACES  places=32 pictures=8 his=0 placed_by_map=0
2026-12-01 12:46:40 UTC  CROP  P04 P04_c01.jpg scan_box=256,147,381,219 size=700x403
2026-12-01 12:46:41 UTC  CROP  P08 P08_c01.jpg scan_box=426,302,744,389 size=700x192
2026-12-01 12:46:41 UTC  CROP  P11 P11_c01.jpg scan_box=844,471,961,525 size=700x323
2026-12-01 12:46:42 UTC  CROP  P12 P12_c01.jpg scan_box=527,546,839,624 size=700x175
2026-12-01 12:46:42 UTC  CROP  P14 P14_c01.jpg scan_box=1220,639,1486,715 size=700x200
2026-12-01 12:46:43 UTC  CROP  P15 P15_c01.jpg scan_box=1020,708,1139,774 size=700x388
2026-12-01 12:46:43 UTC  CROP  P17 P17_c01.jpg scan_box=623,870,1015,996 size=700x225 on=page.jpg
2026-12-01 12:46:44 UTC  CROP  P20 P20_c01.jpg scan_box=1434,1322,1541,1390 size=700x445
2026-12-01 12:46:55 UTC  CROP  P21 P21_c01.jpg scan_box=296,1527,390,1600 size=700x544
2026-12-01 12:46:56 UTC  CROP  P22 P22_c01.jpg scan_box=757,1496,1098,1568 size=700x148
2026-12-01 12:46:56 UTC  CROP  P23 P23_c01.jpg scan_box=1078,1458,1382,1529 size=700x163
2026-12-01 12:46:57 UTC  CROP  P26 P26_c01.jpg scan_box=330,1691,1012,1802 size=700x114 on=page.jpg
2026-12-01 12:46:57 UTC  CROP  P26 P26_c02.jpg scan_box=1022,1703,1498,1794 size=700x134 on=page.jpg
2026-12-01 12:46:58 UTC  CROP  P26 P26_c03.jpg scan_box=713,1705,960,1766 size=700x173 on=G07
2026-12-01 12:46:58 UTC  CROP  P27 P27_c01.jpg scan_box=526,1771,758,1835 size=700x193 on=G07
2026-12-01 12:46:59 UTC  CROP  P27 P27_c02.jpg scan_box=736,1759,1060,1839 size=700x173 on=G07
2026-12-01 12:48:54 UTC  CROP  P27 P27_c03.jpg scan_box=1003,1798,1677,1939 size=700x146 on=page.jpg
2026-12-01 12:48:55 UTC  CROP  P29 P29_c01.jpg scan_box=1120,1935,1349,1993 size=700x177 on=G08
2026-12-01 12:48:55 UTC  CROP  P30 P30_c01.jpg scan_box=354,1969,600,2028 size=700x168 on=G08
2026-12-01 12:48:56 UTC  CROP  P31 P31_c01.jpg scan_box=1308,11,1669,133 size=700x237 on=page.jpg
2026-12-01 12:48:56 UTC  CROP  P32 P32_c01.jpg scan_box=528,1817,1031,1943 size=700x175 on=page.jpg
2026-12-01 12:49:15 UTC  CROP  P28 P28_c01.jpg scan_box=802,1911,961,1982 size=700x313
2026-12-01 12:49:15 UTC  CROP  P29 P29_c02.jpg scan_box=540,1998,663,2062 size=700x364
2026-12-01 12:49:16 UTC  CROP  P30 P30_c02.jpg scan_box=643,1997,933,2067 size=700x169
2026-12-01 12:49:16 UTC  CROP  P18 P18_c01.jpg scan_box=926,1164,1207,1234 size=700x174
2026-12-01 12:49:17 UTC  CROP  P16 P16_c01.jpg scan_box=224,809,635,897 size=700x150 on=page.jpg
2026-12-01 12:49:38 UTC  CROP  P27 P27_c04.jpg scan_box=1418,1821,1532,1897 size=700x467 on=page.jpg
2026-12-01 12:49:38 UTC  CROP  P27 P27_c05.jpg scan_box=1380,1745,1647,1813 size=700x178 on=page.jpg
2026-12-01 12:49:39 UTC  CROP  P24 P24_c01.jpg scan_box=338,1611,639,1663 size=700x121
2026-12-01 12:49:39 UTC  CROP  P07 P07_c01.jpg scan_box=913,226,1112,277 size=700x179
2026-12-01 12:50:25 UTC  READINGS  places=32 letters=52 seen_sha256=067649782bd43839a33994b69bdc8280e9320fc7384d87f0ce9e0926b56732a4
2026-12-01 12:50:35 UTC  CROP  P23 P23_c02.jpg scan_box=1110,1508,1365,1572 size=700x176
2026-12-01 12:50:35 UTC  CROP  P26 P26_c04.jpg scan_box=855,1732,1013,1786 size=700x239
2026-12-01 12:50:36 UTC  CROP  P27 P27_c06.jpg scan_box=802,1783,909,1826 size=700x281 on=G07
2026-12-01 12:50:36 UTC  CROP  P30 P30_c03.jpg scan_box=757,1999,1079,2063 size=700x139 on=G08
2026-12-01 12:51:48 UTC  APPLY  places=32 changed=21 page_sha256=0299cd169d6731139f9cffdfd3957c30e59b9827292997cb802e2ac1370a838a answers_sha256=25669573700cf26ef5aba795840a74a1db47dcaad23fa0e125075fdb38772428 unknown_commands=0
2026-12-01 12:52:20 UTC  DONE  all conditions hold
2026-12-01 13:02:59 UTC  DONE  all conditions hold
```
