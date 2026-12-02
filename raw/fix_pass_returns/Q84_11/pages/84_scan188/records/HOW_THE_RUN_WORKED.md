# How the run worked: Q84_11_84_188

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_11_84_188

Page: cote 84, scan 188. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:36:18 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=20
2026-12-02 11:38:04 UTC  CROP  P01 P01_c01.jpg scan_box=235,71,494,170 size=700x268
2026-12-02 11:38:05 UTC  CROP  P03 P03_c01.jpg scan_box=927,190,1344,311 size=700x203
2026-12-02 11:38:05 UTC  CROP  P04 P04_c01.jpg scan_box=477,461,1289,606 size=700x125 on=G02
2026-12-02 11:38:05 UTC  CROP  P04 P04_c02.jpg scan_box=583,653,850,766 size=700x296 on=G02
2026-12-02 11:38:05 UTC  CROP  P05 P05_c01.jpg scan_box=139,814,947,972 size=700x137
2026-12-02 11:38:06 UTC  CROP  P06 P06_c01.jpg scan_box=146,978,938,1091 size=700x100
2026-12-02 11:38:06 UTC  CROP  P07 P07_c01.jpg scan_box=301,1094,575,1235 size=700x360 on=G03
2026-12-02 11:38:06 UTC  CROP  P08 P08_c01.jpg scan_box=842,1105,1315,1362 size=700x380
2026-12-02 11:38:06 UTC  CROP  P09 P09_c01.jpg scan_box=179,1348,566,1517 size=700x306
2026-12-02 11:38:06 UTC  CROP  P10 P10_c01.jpg scan_box=628,1410,1007,1509 size=700x183
2026-12-02 11:38:07 UTC  CROP  P10 P10_c02.jpg scan_box=1048,1381,1614,1495 size=700x141
2026-12-02 11:38:07 UTC  CROP  P11 P11_c01.jpg scan_box=1248,1441,1661,1588 size=700x249
2026-12-02 11:38:07 UTC  CROP  P12 P12_c01.jpg scan_box=616,1557,1361,1686 size=700x121
2026-12-02 11:38:07 UTC  CROP  P13 P13_c01.jpg scan_box=743,1718,1117,1829 size=700x208
2026-12-02 11:38:07 UTC  CROP  P14 P14_c01.jpg scan_box=767,1808,1121,1911 size=700x204
2026-12-02 11:38:08 UTC  CROP  P15 P15_c01.jpg scan_box=800,1901,995,2042 size=700x506
2026-12-02 11:38:08 UTC  CROP  P16 P16_c01.jpg scan_box=286,1907,677,2006 size=700x177
2026-12-02 11:38:08 UTC  CROP  P18 P18_c01.jpg scan_box=772,2041,1139,2196 size=700x296
2026-12-02 11:38:08 UTC  CROP  P19 P19_c01.jpg scan_box=234,2138,613,2258 size=700x222
2026-12-02 11:38:08 UTC  CROP  P20 P20_c01.jpg scan_box=624,2216,811,2319 size=700x386
2026-12-02 11:38:09 UTC  CROP  X01 X01_c01.jpg scan_box=649,78,1073,167 size=700x147 on=G01
2026-12-02 11:39:35 UTC  CROP  P04 P04_c03.jpg scan_box=883,503,1041,602 size=700x439 on=G02
2026-12-02 11:39:36 UTC  CROP  P12 P12_c02.jpg scan_box=1103,1576,1268,1684 size=700x458
2026-12-02 11:40:20 UTC  READINGS  places=18 letters=34 seen_sha256=d00f35084570a23edb61aed93417faeb3b784b56e0952b5a3e4c7a89ce573723
2026-12-02 11:43:57 UTC  APPLY  places=18 changed=15 page_sha256=22e0ca70aabd155643e9ac6bb87ea69dbd6fc37167b53903dc90c4a78dbdfcfe answers_sha256=c72bac7f6e335e13984172f5098e511f178d5afd6ccd7cf362d6132f0034ae2d unknown_commands=0
2026-12-02 11:43:58 UTC  DONE  all conditions hold
2026-12-02 12:10:44 UTC  DONE  all conditions hold
```
