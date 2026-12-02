# How the run worked: Q67_05_67_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_05_67_033

Page: cote 67, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 12:41:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |

Changed without a close-up: X01 (none (G04 x0.85)).

## The log

```
2026-12-02 12:27:45 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=30
2026-12-02 12:29:43 UTC  CROP  P01 P01_c01.jpg scan_box=451,181,780,284 size=700x219
2026-12-02 12:29:44 UTC  CROP  P02 P02_c01.jpg scan_box=799,160,1193,295 size=700x240
2026-12-02 12:29:44 UTC  CROP  P04 P04_c01.jpg scan_box=1333,387,1579,504 size=700x333
2026-12-02 12:29:45 UTC  CROP  P07 P07_c01.jpg scan_box=337,755,556,912 size=700x502
2026-12-02 12:29:45 UTC  CROP  P08 P08_c01.jpg scan_box=996,731,1114,844 size=700x670
2026-12-02 12:29:46 UTC  CROP  P11 P11_c01.jpg scan_box=1108,841,1606,987 size=700x205
2026-12-02 12:29:46 UTC  CROP  P12 P12_c01.jpg scan_box=1141,946,1586,1091 size=700x228 on=G03
2026-12-02 12:29:46 UTC  CROP  P12 P12_c02.jpg scan_box=165,1137,791,1268 size=700x146 on=G03
2026-12-02 12:29:47 UTC  CROP  P14 P14_c01.jpg scan_box=711,1068,1232,1187 size=700x160
2026-12-02 12:29:47 UTC  CROP  P14 P14_c02.jpg scan_box=1174,1070,1661,1186 size=700x167
2026-12-02 12:29:47 UTC  CROP  P17 P17_c01.jpg scan_box=1416,1483,1606,1574 size=700x335
2026-12-02 12:29:47 UTC  CROP  P21 P21_c01.jpg scan_box=1290,1712,1476,1820 size=700x406
2026-12-02 12:29:48 UTC  CROP  P22 P22_c01.jpg scan_box=172,1971,296,2122 size=575x700
2026-12-02 12:29:48 UTC  CROP  P23 P23_c01.jpg scan_box=1304,1992,1652,2139 size=700x296
2026-12-02 12:29:48 UTC  CROP  P25 P25_c01.jpg scan_box=792,2247,1155,2375 size=700x247
2026-12-02 12:29:48 UTC  CROP  P26 P26_c01.jpg scan_box=907,2342,1128,2435 size=700x295
2026-12-02 12:29:49 UTC  CROP  P28 P28_c01.jpg scan_box=1510,2387,1678,2482 size=700x396
2026-12-02 12:29:49 UTC  CROP  P30 P30_c01.jpg scan_box=922,2768,1044,2863 size=700x545
2026-12-02 12:29:49 UTC  CROP  P31 P31_c01.jpg scan_box=1774,1236,2071,1405 size=700x398 on=G03
2026-12-02 12:32:03 UTC  READINGS  places=17 letters=33 seen_sha256=b80511e03e78e5fbf85bbfa25cd18ba00c4dea0100ef302cb426e0ae2965041c
2026-12-02 12:35:37 UTC  CROP  X02 X02_c01.jpg scan_box=1606,739,1693,819 size=700x644 on=G02
2026-12-02 12:38:21 UTC  APPLY  places=17 changed=10 page_sha256=7d7188f0eacbd5c04cd0d4655061a1179346811a07d44f7c0fe840085fec1e0b answers_sha256=366bd1314808dbd27a7c566e6d3f35a7aa0b49ebfd036b04f92c73e9ba87bfd0 unknown_commands=0
2026-12-02 12:38:22 UTC  DONE  all conditions hold
2026-12-02 12:41:35 UTC  DONE  all conditions hold
```
