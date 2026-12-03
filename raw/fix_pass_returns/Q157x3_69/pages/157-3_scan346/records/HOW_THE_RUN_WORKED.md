# How the run worked: Q157x3_69_157-3_346

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_69_157-3_346

Page: cote 157-3, scan 346. Written by tools/done.py from out/progress.log, 2026-12-03 16:25:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:55:19 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=29
2026-12-03 15:57:11 UTC  CROP  P01 P01_c01.jpg scan_box=654,32,747,98 size=700x497
2026-12-03 15:57:11 UTC  CROP  P02 P02_c01.jpg scan_box=609,92,693,163 size=700x592
2026-12-03 15:57:11 UTC  CROP  P03 P03_c01.jpg scan_box=1478,102,1544,161 size=700x626
2026-12-03 15:57:12 UTC  CROP  P08 P08_c01.jpg scan_box=694,662,962,782 size=700x313
2026-12-03 15:57:12 UTC  CROP  P09 P09_c01.jpg scan_box=248,805,516,904 size=700x259
2026-12-03 15:57:12 UTC  CROP  P11 P11_c01.jpg scan_box=964,972,1537,1082 size=700x134 on=G02
2026-12-03 15:57:12 UTC  CROP  P16 P16_c01.jpg scan_box=1538,1275,1662,1367 size=700x519
2026-12-03 15:57:12 UTC  CROP  P18 P18_c01.jpg scan_box=989,1506,1307,1599 size=700x205
2026-12-03 15:57:13 UTC  CROP  P20 P20_c01.jpg scan_box=393,1768,468,1848 size=656x700
2026-12-03 15:57:13 UTC  CROP  P21 P21_c01.jpg scan_box=758,1744,841,1808 size=700x540
2026-12-03 15:57:13 UTC  CROP  P24 P24_c01.jpg scan_box=661,1956,948,2070 size=700x278
2026-12-03 15:57:13 UTC  CROP  P26 P26_c01.jpg scan_box=802,2089,1163,2187 size=700x190
2026-12-03 15:57:13 UTC  CROP  P27 P27_c01.jpg scan_box=313,2181,600,2303 size=700x298 on=M01
2026-12-03 15:57:14 UTC  CROP  P28 P28_c01.jpg scan_box=664,2186,772,2276 size=700x583
2026-12-03 15:57:14 UTC  CROP  P29 P29_c01.jpg scan_box=1162,2258,1262,2330 size=700x504
2026-12-03 15:57:14 UTC  CROP  P30 P30_c01.jpg scan_box=46,1885,461,2132 size=700x417
2026-12-03 15:57:14 UTC  CROP  P30 P30_c02.jpg scan_box=38,2039,508,2348 size=700x460
2026-12-03 15:57:15 UTC  CROP  P30 P30_c03.jpg scan_box=399,1961,827,2304 size=700x561
2026-12-03 15:59:45 UTC  READINGS  places=16 letters=16 seen_sha256=f55ff14180b53237ba910e4f5e9250a89d51841845fe466210e0bff9d3596905
2026-12-03 16:01:42 UTC  CROP  X01 X01_c01.jpg scan_box=839,1700,1204,1800 size=700x192 on=G04
2026-12-03 16:01:42 UTC  CROP  X02 X02_c01.jpg scan_box=702,1872,765,1936 size=689x700 on=G04
2026-12-03 16:01:42 UTC  CROP  X03 X03_c01.jpg scan_box=236,1689,410,1781 size=700x370 on=G04
2026-12-03 16:01:42 UTC  CROP  X04 X04_c01.jpg scan_box=1330,825,1401,885 size=700x592 on=G02
2026-12-03 16:01:43 UTC  CROP  X05 X05_c01.jpg scan_box=763,1105,911,1213 size=700x511 on=G04
2026-12-03 16:07:35 UTC  APPLY  places=16 changed=14 page_sha256=f5a2a2999c652dcc7f34c44a979a1019ae9393c4305d6b796063317c47ed3a8c answers_sha256=9650a0fc7ba09c0fa2b052f8285f55552e5f03f3058acb77ba6e3b0bf42497d7 unknown_commands=0
2026-12-03 16:07:36 UTC  DONE  all conditions hold
2026-12-03 16:16:30 UTC  DONE  all conditions hold
2026-12-03 16:25:44 UTC  DONE  all conditions hold
```
