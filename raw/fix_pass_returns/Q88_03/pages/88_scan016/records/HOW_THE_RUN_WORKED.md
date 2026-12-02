# How the run worked: Q88_03_88_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q88_03_88_016

Page: cote 88, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 09:06:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:55 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=25
2026-12-02 08:45:52 UTC  CROP  P01 P01_c01.jpg scan_box=268,71,498,150 size=700x240
2026-12-02 08:45:52 UTC  CROP  P01 P01_c02.jpg scan_box=509,25,977,148 size=700x184
2026-12-02 08:45:52 UTC  CROP  P03 P03_c01.jpg scan_box=277,166,621,269 size=700x210
2026-12-02 08:45:52 UTC  CROP  P04 P04_c01.jpg scan_box=1146,167,1280,277 size=700x575
2026-12-02 08:45:53 UTC  CROP  P05 P05_c01.jpg scan_box=260,586,537,715 size=700x326
2026-12-02 08:45:53 UTC  CROP  P06 P06_c01.jpg scan_box=251,708,493,842 size=700x388
2026-12-02 08:45:53 UTC  CROP  P08 P08_c01.jpg scan_box=612,823,717,901 size=700x520
2026-12-02 08:45:53 UTC  CROP  P09 P09_c01.jpg scan_box=894,900,1039,1054 size=659x700
2026-12-02 08:45:53 UTC  CROP  P11 P11_c01.jpg scan_box=1095,1047,1222,1173 size=700x694
2026-12-02 08:45:53 UTC  CROP  P12 P12_c01.jpg scan_box=259,1315,544,1421 size=700x260
2026-12-02 08:45:54 UTC  CROP  P13 P13_c01.jpg scan_box=832,1284,952,1420 size=618x700
2026-12-02 08:45:54 UTC  CROP  P14 P14_c01.jpg scan_box=1091,1284,1235,1412 size=700x622
2026-12-02 08:45:54 UTC  CROP  P15 P15_c01.jpg scan_box=1199,1387,1608,1511 size=700x212
2026-12-02 08:45:54 UTC  CROP  P15 P15_c02.jpg scan_box=282,1551,594,1653 size=700x229
2026-12-02 08:45:54 UTC  CROP  P18 P18_c01.jpg scan_box=268,1768,734,1929 size=700x242
2026-12-02 08:45:55 UTC  CROP  P19 P19_c01.jpg scan_box=940,1756,1168,1866 size=700x338
2026-12-02 08:45:55 UTC  CROP  P20 P20_c01.jpg scan_box=1235,1722,1666,1855 size=700x216
2026-12-02 08:45:55 UTC  CROP  P21 P21_c01.jpg scan_box=1343,1800,1500,1876 size=700x339
2026-12-02 08:45:55 UTC  CROP  P22 P22_c01.jpg scan_box=1084,2046,1532,2180 size=700x209
2026-12-02 08:45:55 UTC  CROP  P22 P22_c02.jpg scan_box=52,2065,389,2263 size=700x411
2026-12-02 08:45:55 UTC  CROP  P23 P23_c01.jpg scan_box=349,2277,774,2346 size=700x114
2026-12-02 08:45:56 UTC  CROP  P24 P24_c01.jpg scan_box=797,2288,883,2346 size=700x472
2026-12-02 08:45:56 UTC  CROP  P25 P25_c01.jpg scan_box=1318,2266,1597,2340 size=700x186
2026-12-02 08:45:56 UTC  CROP  P26 P26_c01.jpg scan_box=15,119,363,586 size=522x700 on=page.jpg
2026-12-02 08:45:56 UTC  CROP  P27 P27_c01.jpg scan_box=7,518,371,981 size=550x700 on=page.jpg
2026-12-02 08:45:56 UTC  CROP  P27 P27_c02.jpg scan_box=11,849,311,1328 size=438x700 on=page.jpg
2026-12-02 08:50:43 UTC  READINGS  places=23 letters=44 seen_sha256=99ffd5e42fbb66bf054cb40a364d53b2e09594acbdabdaa279953b8471762826
2026-12-02 08:51:50 UTC  CROP  P23 P23_c02.jpg scan_box=471,2292,726,2342 size=700x137
2026-12-02 08:56:59 UTC  APPLY  places=23 changed=8 page_sha256=33583a0a97434fac25dfb0fd2b4a02f736dd70227eb3b09c34891d59bb6b1e3d answers_sha256=7bcd8e131e5f5d513332b594f15eac0d7f6bee6e3abeb31c30f20a132d1df536 unknown_commands=0
2026-12-02 08:56:59 UTC  DONE  all conditions hold
2026-12-02 09:00:28 UTC  DONE  all conditions hold
2026-12-02 09:06:12 UTC  DONE  all conditions hold
```
