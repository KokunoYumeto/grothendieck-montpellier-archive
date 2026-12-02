# How the run worked: Q105_04_105_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_04_105_012

Page: cote 105, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:35:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 1 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: P08 (none (G01 x0.71)).

## The log

```
2026-12-02 08:50:50 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=27
2026-12-02 08:52:04 UTC  CROP  P02 P02_c01.jpg scan_box=1270,52,1594,144 size=700x199
2026-12-02 08:52:04 UTC  CROP  P04 P04_c01.jpg scan_box=1859,63,2197,165 size=700x211
2026-12-02 08:52:04 UTC  CROP  P06 P06_c01.jpg scan_box=790,372,1114,493 size=700x261
2026-12-02 08:52:04 UTC  CROP  P07 P07_c01.jpg scan_box=1697,408,2217,522 size=700x153
2026-12-02 08:52:04 UTC  CROP  P10 P10_c01.jpg scan_box=235,817,825,981 size=700x195
2026-12-02 08:52:04 UTC  CROP  P10 P10_c02.jpg scan_box=315,981,1009,1300 size=700x322
2026-12-02 08:52:05 UTC  CROP  P11 P11_c01.jpg scan_box=270,1489,531,1578 size=700x239
2026-12-02 08:52:05 UTC  CROP  P12 P12_c01.jpg scan_box=298,1409,1012,1702 size=700x287
2026-12-02 08:52:05 UTC  CROP  P14 P14_c01.jpg scan_box=892,1638,1714,1794 size=700x133
2026-12-02 08:52:05 UTC  CROP  P15 P15_c01.jpg scan_box=946,1773,1280,1886 size=700x237
2026-12-02 08:52:05 UTC  CROP  P16 P16_c01.jpg scan_box=1508,1788,2017,1908 size=700x165
2026-12-02 08:52:05 UTC  CROP  P18 P18_c01.jpg scan_box=1159,1887,1722,2013 size=700x157
2026-12-02 08:52:06 UTC  CROP  P19 P19_c01.jpg scan_box=223,2099,714,2241 size=700x202
2026-12-02 08:52:06 UTC  CROP  P24 P24_c01.jpg scan_box=745,2545,1151,2643 size=700x169
2026-12-02 08:52:06 UTC  CROP  P25 P25_c01.jpg scan_box=1079,2491,1644,2612 size=700x150
2026-12-02 08:52:06 UTC  CROP  P27 P27_c01.jpg scan_box=1010,2614,1718,2904 size=700x287 on=G05
2026-12-02 08:53:07 UTC  CROP  P12 P12_c02.jpg scan_box=1287,1370,2109,1554 size=700x157
2026-12-02 08:53:07 UTC  CROP  P14 P14_c02.jpg scan_box=908,1658,1222,1786 size=700x285
2026-12-02 08:53:07 UTC  CROP  P19 P19_c02.jpg scan_box=828,1994,1049,2101 size=700x339
2026-12-02 08:53:07 UTC  CROP  P16 P16_c02.jpg scan_box=1363,1791,1682,1899 size=700x237
2026-12-02 08:54:40 UTC  READINGS  places=20 letters=38 seen_sha256=1e54b5e8f53db21401cc71276ddc4f4521d4e249c1c9ad42b7c59e7727d379b3
2026-12-02 08:55:44 UTC  CROP  P04 P04_c02.jpg scan_box=205,177,531,297 size=700x258
2026-12-02 08:55:44 UTC  CROP  P28 P28_c01.jpg scan_box=1891,960,2194,1113 size=700x353 on=G03
2026-12-02 08:55:44 UTC  CROP  P29 P29_c01.jpg scan_box=1873,1752,2216,1975 size=700x455 on=G04
2026-12-02 08:55:44 UTC  CROP  P19 P19_c03.jpg scan_box=1157,1996,1267,2092 size=700x611
2026-12-02 08:57:39 UTC  CROP-REFUSED  P19 used=24 cap=24
2026-12-02 08:59:07 UTC  APPLY  places=20 changed=8 page_sha256=c4392ccad0b1a2162e30e891062b29e743dd0fde41b63bab20fbcb60791ca2d9 answers_sha256=a5c5eae49a8e2933fffdb5bce15f05c008fa74401e407a2832b43995e4a08d12 unknown_commands=0
2026-12-02 08:59:07 UTC  DONE  all conditions hold
2026-12-02 09:35:19 UTC  DONE  all conditions hold
```
