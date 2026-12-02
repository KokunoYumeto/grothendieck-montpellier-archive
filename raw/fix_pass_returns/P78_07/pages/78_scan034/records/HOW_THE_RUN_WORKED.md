# How the run worked: P78_07_78_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_07_78_034

Page: cote 78, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 08:30:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 16 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:44:11 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=31
2026-12-02 07:59:23 UTC  CROP  P02 P02_c01.jpg scan_box=878,180,1054,253 size=700x290
2026-12-02 07:59:23 UTC  CROP  P03 P03_c01.jpg scan_box=1209,388,1267,444 size=700x676
2026-12-02 07:59:23 UTC  CROP  P06 P06_c01.jpg scan_box=786,688,887,796 size=655x700
2026-12-02 07:59:23 UTC  CROP  P07 P07_c01.jpg scan_box=1522,677,1647,761 size=700x470
2026-12-02 07:59:23 UTC  CROP  P08 P08_c01.jpg scan_box=1039,825,1154,912 size=700x530
2026-12-02 07:59:24 UTC  CROP  P09 P09_c01.jpg scan_box=642,1001,764,1088 size=700x499
2026-12-02 07:59:24 UTC  CROP  P09 P09_c02.jpg scan_box=937,996,1024,1057 size=700x491
2026-12-02 07:59:24 UTC  CROP  P10 P10_c01.jpg scan_box=314,1081,544,1192 size=700x338
2026-12-02 07:59:24 UTC  CROP  P12 P12_c01.jpg scan_box=1013,1173,1193,1273 size=700x389
2026-12-02 07:59:24 UTC  CROP  P13 P13_c01.jpg scan_box=1280,1169,1429,1262 size=700x437
2026-12-02 07:59:24 UTC  CROP  P14 P14_c01.jpg scan_box=615,1290,750,1382 size=700x477
2026-12-02 07:59:24 UTC  CROP  P16 P16_c01.jpg scan_box=510,1503,610,1587 size=700x588
2026-12-02 07:59:25 UTC  CROP  P18 P18_c01.jpg scan_box=1095,1494,1590,1576 size=700x116
2026-12-02 07:59:25 UTC  CROP  P20 P20_c01.jpg scan_box=1025,2067,1171,2154 size=700x417 on=G04
2026-12-02 07:59:25 UTC  CROP  P21 P21_c01.jpg scan_box=704,2178,1081,2272 size=700x175 on=G04
2026-12-02 07:59:25 UTC  CROP  P21 P21_c02.jpg scan_box=1110,2176,1314,2266 size=700x309 on=G04
2026-12-02 07:59:25 UTC  CROP  P22 P22_c01.jpg scan_box=756,1701,1017,1778 size=700x207 on=G04
2026-12-02 07:59:25 UTC  CROP  P23 P23_c01.jpg scan_box=383,1762,731,1879 size=700x235
2026-12-02 07:59:25 UTC  CROP  P24 P24_c01.jpg scan_box=405,1876,630,1946 size=700x218
2026-12-02 07:59:25 UTC  CROP  P25 P25_c01.jpg scan_box=678,1851,945,1923 size=700x189
2026-12-02 07:59:26 UTC  CROP  P26 P26_c01.jpg scan_box=995,1821,1206,1901 size=700x265
2026-12-02 07:59:26 UTC  CROP  P27 P27_c01.jpg scan_box=368,1952,795,2041 size=700x146
2026-12-02 07:59:26 UTC  CROP  P27 P27_c02.jpg scan_box=1030,1922,1287,2021 size=700x270
2026-12-02 07:59:26 UTC  CROP  P28 P28_c01.jpg scan_box=1342,1889,1561,1981 size=700x294
2026-12-02 07:59:26 UTC  CROP  P29 P29_c01.jpg scan_box=483,2215,575,2317 size=631x700
2026-12-02 08:00:46 UTC  CROP  P18 P18_c02.jpg scan_box=299,1597,492,1708 size=700x403
2026-12-02 08:00:46 UTC  CROP  P28 P28_c02.jpg scan_box=672,2030,1153,2106 size=700x111
2026-12-02 08:01:27 UTC  READINGS  places=24 letters=48 seen_sha256=d97a252f23fe1d72b7b8b7a48119a009b02895b481ee634016a73860bf2fdffc
2026-12-02 08:03:53 UTC  APPLY  places=24 changed=6 page_sha256=944aa932763acd111b70a9e787dd6e670cbe42274623f4b826215868cdfae36b answers_sha256=be982bbae1be83377345b3d11c91c0b5cb10bd0a83940b9f41fc5202acfab0cf unknown_commands=0
2026-12-02 08:03:53 UTC  DONE  all conditions hold
2026-12-02 08:23:05 UTC  APPLY  places=24 changed=6 page_sha256=944aa932763acd111b70a9e787dd6e670cbe42274623f4b826215868cdfae36b answers_sha256=f491c9f0a2dfebf2e43fca392b79c64f772f22f005c7d00076ad8246474cce03 unknown_commands=0
2026-12-02 08:23:05 UTC  DONE  all conditions hold
2026-12-02 08:25:20 UTC  DONE  all conditions hold
2026-12-02 08:30:34 UTC  DONE  all conditions hold
```
