# How the run worked: Q34_02_34_168

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_02_34_168

Page: cote 34, scan 168. Written by tools/done.py from out/progress.log, 2026-12-02 09:02:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:41:28 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=35
2026-12-02 08:42:28 UTC  CROP  P01 P01_c01.jpg scan_box=415,46,628,134 size=700x289
2026-12-02 08:42:28 UTC  CROP  P02 P02_c01.jpg scan_box=1038,55,1349,156 size=700x227
2026-12-02 08:42:28 UTC  CROP  P03 P03_c01.jpg scan_box=238,232,398,324 size=700x402
2026-12-02 08:42:28 UTC  CROP  P07 P07_c01.jpg scan_box=1106,426,1649,526 size=700x129
2026-12-02 08:42:28 UTC  CROP  P07 P07_c02.jpg scan_box=154,467,766,559 size=700x105
2026-12-02 08:42:29 UTC  CROP  P10 P10_c01.jpg scan_box=1028,532,1649,646 size=700x129
2026-12-02 08:42:29 UTC  CROP  P11 P11_c01.jpg scan_box=259,598,437,661 size=700x248
2026-12-02 08:42:29 UTC  CROP  P12 P12_c01.jpg scan_box=306,637,939,743 size=700x117
2026-12-02 08:42:29 UTC  CROP  P15 P15_c01.jpg scan_box=409,745,511,826 size=700x556
2026-12-02 08:42:29 UTC  CROP  P17 P17_c01.jpg scan_box=275,879,1016,1010 size=700x124
2026-12-02 08:42:29 UTC  CROP  P19 P19_c01.jpg scan_box=770,947,1018,1026 size=700x223
2026-12-02 08:42:30 UTC  CROP  P20 P20_c01.jpg scan_box=955,1009,1399,1124 size=700x181
2026-12-02 08:42:30 UTC  CROP  P21 P21_c01.jpg scan_box=272,1147,741,1244 size=700x145
2026-12-02 08:42:30 UTC  CROP  P23 P23_c01.jpg scan_box=971,1133,1546,1241 size=700x131
2026-12-02 08:42:30 UTC  CROP  P24 P24_c01.jpg scan_box=968,1300,1245,1402 size=700x258
2026-12-02 08:42:30 UTC  CROP  P25 P25_c01.jpg scan_box=393,1399,1212,1493 size=700x80
2026-12-02 08:42:30 UTC  CROP  P26 P26_c01.jpg scan_box=3,1416,395,1709 size=700x523 on=page.jpg
2026-12-02 08:43:02 UTC  CROP  P27 P27_c01.jpg scan_box=1279,1412,1625,1511 size=700x200
2026-12-02 08:43:02 UTC  CROP  P28 P28_c01.jpg scan_box=830,1598,1287,1722 size=700x190
2026-12-02 08:43:02 UTC  CROP  P29 P29_c01.jpg scan_box=429,1787,800,1886 size=700x187
2026-12-02 08:43:02 UTC  CROP  P30 P30_c01.jpg scan_box=1438,1768,1558,1866 size=700x572
2026-12-02 08:43:02 UTC  CROP  P31 P31_c01.jpg scan_box=322,1888,467,1978 size=700x434
2026-12-02 08:43:02 UTC  CROP  P32 P32_c01.jpg scan_box=1388,1857,1603,1931 size=700x241
2026-12-02 08:43:02 UTC  CROP  P33 P33_c01.jpg scan_box=442,1948,676,2040 size=700x275
2026-12-02 08:43:03 UTC  CROP  P34 P34_c01.jpg scan_box=1024,1936,1130,2012 size=700x502
2026-12-02 08:43:03 UTC  CROP  P35 P35_c01.jpg scan_box=854,2011,948,2097 size=700x640
2026-12-02 08:43:03 UTC  CROP  P36 P36_c01.jpg scan_box=11,862,345,1166 size=700x637 on=page.jpg
2026-12-02 08:43:03 UTC  CROP  P37 P37_c01.jpg scan_box=11,1090,372,1481 size=646x700 on=page.jpg
2026-12-02 08:43:03 UTC  CROP  P19 P19_c02.jpg scan_box=515,1054,768,1148 size=700x260
2026-12-02 08:43:03 UTC  CROP  P21 P21_c02.jpg scan_box=793,1049,1649,1179 size=700x106
2026-12-02 08:44:34 UTC  READINGS  places=27 letters=50 seen_sha256=c814e009f272fb79b0f5809c898ef2ca2dbfb2d0aa76b02d0c7f6a0cbff01146
2026-12-02 08:46:16 UTC  CROP  P11 P11_c02.jpg scan_box=406,584,1049,662 size=700x85
2026-12-02 08:46:16 UTC  CROP  P37 P37_c02.jpg scan_box=60,1280,319,1481 size=700x543 on=page.jpg
2026-12-02 08:49:26 UTC  APPLY  places=27 changed=18 page_sha256=b9e1d05dd335cca76398e8da704fc0d0bafab5e40d1b486c76fd3fd70726d40a answers_sha256=c7a52737ab3605b3f060aeb642a7364786345cbc37f9d3e5f19c9b2e83b12f96 unknown_commands=0
2026-12-02 08:49:26 UTC  DONE  all conditions hold
2026-12-02 09:02:43 UTC  DONE  all conditions hold
```
