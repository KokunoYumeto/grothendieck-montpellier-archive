# How the run worked: Q137_01_137_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_01_137_004

Page: cote 137, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 45 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 18 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 12 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 16 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 34 |
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:26:40 UTC  PLACES  places=38 pictures=1 his=0 placed_by_map=43
2026-12-02 08:27:39 UTC  CROP  P02 P02_c01.jpg scan_box=585,47,709,124 size=700x435 on=page.jpg
2026-12-02 08:27:39 UTC  CROP  P03 P03_c01.jpg scan_box=1187,43,1622,128 size=700x137 on=page.jpg
2026-12-02 08:27:40 UTC  CROP  P04 P04_c01.jpg scan_box=99,107,375,231 size=700x314 on=page.jpg
2026-12-02 08:27:40 UTC  CROP  P05 P05_c01.jpg scan_box=362,111,538,215 size=700x414 on=page.jpg
2026-12-02 08:27:40 UTC  CROP  P06 P06_c01.jpg scan_box=1171,95,1614,211 size=700x183 on=page.jpg
2026-12-02 08:27:40 UTC  CROP  P07 P07_c01.jpg scan_box=438,183,1028,327 size=700x171 on=page.jpg
2026-12-02 08:27:40 UTC  CROP  P07 P07_c02.jpg scan_box=980,195,1622,323 size=700x140 on=page.jpg
2026-12-02 08:27:40 UTC  CROP  P08 P08_c01.jpg scan_box=183,319,861,487 size=700x173 on=page.jpg
2026-12-02 08:27:40 UTC  CROP  P09 P09_c01.jpg scan_box=805,430,1267,554 size=700x188 on=page.jpg
2026-12-02 08:27:41 UTC  CROP  P10 P10_c01.jpg scan_box=179,522,921,666 size=700x136 on=page.jpg
2026-12-02 08:27:41 UTC  CROP  P13 P13_c01.jpg scan_box=617,745,1068,857 size=700x174 on=page.jpg
2026-12-02 08:27:41 UTC  CROP  P15 P15_c01.jpg scan_box=1379,749,1626,865 size=700x329 on=page.jpg
2026-12-02 08:27:41 UTC  CROP  P17 P17_c01.jpg scan_box=230,831,518,895 size=700x156
2026-12-02 08:27:41 UTC  CROP  P18 P18_c01.jpg scan_box=387,889,595,979 size=700x303
2026-12-02 08:27:41 UTC  CROP  P21 P21_c01.jpg scan_box=1088,837,1626,985 size=700x193 on=page.jpg
2026-12-02 08:27:41 UTC  CROP  P22 P22_c01.jpg scan_box=189,982,606,1057 size=700x126
2026-12-02 08:27:42 UTC  CROP  P23 P23_c01.jpg scan_box=547,1038,1030,1294 size=700x371
2026-12-02 08:27:42 UTC  CROP  P24 P24_c01.jpg scan_box=339,1307,579,1394 size=700x254
2026-12-02 08:27:42 UTC  CROP  P25 P25_c01.jpg scan_box=797,1272,1626,1412 size=700x118 on=page.jpg
2026-12-02 08:27:42 UTC  CROP  P27 P27_c01.jpg scan_box=988,1407,1626,1508 size=700x111 on=page.jpg
2026-12-02 08:27:42 UTC  CROP  P28 P28_c01.jpg scan_box=554,1528,965,1611 size=700x141
2026-12-02 08:28:12 UTC  CROP  P30 P30_c01.jpg scan_box=1016,1639,1642,1763 size=700x139 on=page.jpg
2026-12-02 08:28:12 UTC  CROP  P31 P31_c01.jpg scan_box=506,1750,1192,1882 size=700x135 on=page.jpg
2026-12-02 08:28:12 UTC  CROP  P32 P32_c01.jpg scan_box=1143,1742,1622,1870 size=700x187 on=page.jpg
2026-12-02 08:28:12 UTC  CROP  P33 P33_c01.jpg scan_box=203,1870,849,2090 size=700x238 on=page.jpg
2026-12-02 08:28:12 UTC  CROP  P33 P33_c02.jpg scan_box=805,1862,1459,2090 size=700x244 on=page.jpg
2026-12-02 08:28:12 UTC  CROP  P33 P33_c03.jpg scan_box=1335,1886,1634,2082 size=700x459 on=page.jpg
2026-12-02 08:28:12 UTC  CROP  P34 P34_c01.jpg scan_box=191,2105,462,2209 size=700x269 on=page.jpg
2026-12-02 08:28:13 UTC  CROP  P35 P35_c01.jpg scan_box=546,2101,789,2205 size=700x300 on=page.jpg
2026-12-02 08:28:13 UTC  CROP  P36 P36_c01.jpg scan_box=765,2101,1012,2197 size=700x272 on=page.jpg
2026-12-02 08:28:13 UTC  CROP  P37 P37_c01.jpg scan_box=1032,2097,1303,2201 size=700x269 on=page.jpg
2026-12-02 08:28:13 UTC  CROP  P38 P38_c01.jpg scan_box=1303,2089,1622,2201 size=700x246 on=page.jpg
2026-12-02 08:28:13 UTC  CROP  P39 P39_c01.jpg scan_box=215,2185,809,2293 size=700x127 on=page.jpg
2026-12-02 08:28:13 UTC  CROP  P40 P40_c01.jpg scan_box=781,2177,1351,2277 size=700x123 on=page.jpg
2026-12-02 08:28:13 UTC  CROP  P41 P41_c01.jpg scan_box=1195,2165,1642,2293 size=700x200 on=page.jpg
2026-12-02 08:28:14 UTC  CROP  P42 P42_c01.jpg scan_box=195,2253,773,2329 size=700x92 on=page.jpg
2026-12-02 08:28:14 UTC  CROP  P43 P43_c01.jpg scan_box=765,2241,1411,2329 size=700x95 on=page.jpg
2026-12-02 08:29:26 UTC  CROP  P19 P19_c01.jpg scan_box=689,861,1116,977 size=700x190 on=page.jpg
2026-12-02 08:29:26 UTC  CROP  P20 P20_c01.jpg scan_box=1032,849,1196,957 size=700x461 on=page.jpg
2026-12-02 08:29:26 UTC  CROP  P27 P27_c02.jpg scan_box=167,1473,530,1616 size=700x276
2026-12-02 08:29:26 UTC  CROP  P38 P38_c02.jpg scan_box=1163,2097,1319,2205 size=700x485 on=page.jpg
2026-12-02 08:29:26 UTC  CROP  P39 P39_c02.jpg scan_box=1355,2081,1550,2193 size=700x402 on=page.jpg
2026-12-02 08:29:26 UTC  CROP  P40 P40_c02.jpg scan_box=502,2185,674,2289 size=700x423 on=page.jpg
2026-12-02 08:29:26 UTC  CROP  P41 P41_c02.jpg scan_box=729,2177,1012,2277 size=700x247 on=page.jpg
2026-12-02 08:29:27 UTC  CROP  P43 P43_c02.jpg scan_box=1315,2221,1646,2325 size=700x220 on=page.jpg
2026-12-02 08:30:07 UTC  READINGS  places=38 letters=70 seen_sha256=01cdd3b82b9c0a2ac9851bf7f8d0709c2941c6630779e7b02d7c41b55d500ea2
2026-12-02 08:33:00 UTC  APPLY  places=38 changed=34 page_sha256=010c47739e71bdb129b34ec38e2be43d3256e3b4bbfd1dcd2b189ac482ecd5c2 answers_sha256=d6515b38b3a72b4bd1d41d471f0737d9aa55ff073b8c39cbbe5b5d1257350c90 unknown_commands=0
2026-12-02 08:33:00 UTC  DONE  all conditions hold
2026-12-02 09:05:44 UTC  DONE  all conditions hold
```
