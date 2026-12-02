# How the run worked: Q91_14_91_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_14_91_101

Page: cote 91, scan 101. Written by tools/done.py from out/progress.log, 2026-12-02 09:41:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PLAIN | 1 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:34:08 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=16
2026-12-02 08:35:55 UTC  CROP  P01 P01_c01.jpg scan_box=307,103,748,165 size=700x98
2026-12-02 08:35:55 UTC  CROP  P02 P02_c01.jpg scan_box=344,148,870,244 size=700x128
2026-12-02 08:35:56 UTC  CROP  P02 P02_c02.jpg scan_box=1125,128,1677,223 size=700x120
2026-12-02 08:35:56 UTC  CROP  P03 P03_c01.jpg scan_box=464,477,660,560 size=700x296
2026-12-02 08:35:57 UTC  CROP  P04 P04_c01.jpg scan_box=355,608,761,680 size=700x124
2026-12-02 08:35:58 UTC  CROP  P05 P05_c01.jpg scan_box=785,545,1019,610 size=700x194
2026-12-02 08:35:58 UTC  CROP  P07 P07_c01.jpg scan_box=452,893,687,966 size=700x217
2026-12-02 08:35:58 UTC  CROP  P07 P07_c02.jpg scan_box=1278,936,1669,1082 size=700x261
2026-12-02 08:35:59 UTC  CROP  P08 P08_c01.jpg scan_box=961,1156,1598,1231 size=700x82
2026-12-02 08:35:59 UTC  CROP  P09 P09_c01.jpg scan_box=1065,1198,1602,1315 size=700x153
2026-12-02 08:35:59 UTC  CROP  P10 P10_c01.jpg scan_box=203,1270,726,1341 size=700x95
2026-12-02 08:35:59 UTC  CROP  P10 P10_c02.jpg scan_box=283,1483,1418,1548 size=700x40
2026-12-02 08:36:00 UTC  CROP  P12 P12_c01.jpg scan_box=1000,1597,1123,1691 size=700x535
2026-12-02 08:36:00 UTC  CROP  P12 P12_c02.jpg scan_box=1229,1601,1480,1692 size=700x254
2026-12-02 08:36:00 UTC  CROP  P13 P13_c01.jpg scan_box=431,1737,599,1795 size=700x242
2026-12-02 08:36:00 UTC  CROP  P14 P14_c01.jpg scan_box=609,1731,784,1797 size=700x264
2026-12-02 08:36:01 UTC  CROP  P15 P15_c01.jpg scan_box=471,1798,834,1861 size=700x121
2026-12-02 08:36:01 UTC  CROP  P16 P16_c01.jpg scan_box=410,1935,610,2033 size=700x343
2026-12-02 08:36:01 UTC  CROP  P17 P17_c01.jpg scan_box=270,403,335,488 size=535x700 on=page.jpg
2026-12-02 08:37:01 UTC  READINGS  places=15 letters=29 seen_sha256=42e9ba4fcc1f81bdcbcbcbf006fb140e1969a7c1f22beff6e3101e689c6f0e36
2026-12-02 08:38:23 UTC  CROP  P10 P10_c03.jpg scan_box=285,1474,651,1546 size=700x138
2026-12-02 08:38:23 UTC  CROP  P17 P17_c02.jpg scan_box=1321,931,1666,1060 size=700x262 on=G03
2026-12-02 08:41:34 UTC  APPLY  places=15 changed=9 page_sha256=56d24b46dfd4449bfa5c6d9981d0a04d8225bb987d330979495b559d004082d6 answers_sha256=073e586b1e011cef592e2512763ebe5b3cb94b122b85c87d0fae4d30b37a59b6 unknown_commands=0
2026-12-02 08:41:34 UTC  DONE  all conditions hold
2026-12-02 09:40:41 UTC  APPLY  places=15 changed=9 page_sha256=56d24b46dfd4449bfa5c6d9981d0a04d8225bb987d330979495b559d004082d6 answers_sha256=950b67f51ec9a1544410529a78b6eeff5be9a0e67933c3387af3fb997bb9a3d0 unknown_commands=0
2026-12-02 09:40:41 UTC  DONE  all conditions hold
2026-12-02 09:41:54 UTC  DONE  all conditions hold
```
