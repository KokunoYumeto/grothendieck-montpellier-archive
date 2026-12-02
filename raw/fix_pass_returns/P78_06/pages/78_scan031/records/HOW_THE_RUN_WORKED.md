# How the run worked: P78_06_78_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_06_78_031

Page: cote 78, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 08:12:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 9 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:04:13 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=29
2026-12-02 08:05:33 UTC  CROP  P02 P02_c01.jpg scan_box=1428,93,1500,169 size=663x700
2026-12-02 08:05:34 UTC  CROP  P03 P03_c01.jpg scan_box=495,156,715,244 size=700x280
2026-12-02 08:05:34 UTC  CROP  P04 P04_c01.jpg scan_box=292,233,971,321 size=700x91
2026-12-02 08:05:35 UTC  CROP  P06 P06_c01.jpg scan_box=552,425,730,519 size=700x370
2026-12-02 08:05:35 UTC  CROP  P08 P08_c01.jpg scan_box=1068,551,1194,651 size=700x556
2026-12-02 08:05:36 UTC  CROP  P09 P09_c01.jpg scan_box=479,693,565,783 size=669x700
2026-12-02 08:05:36 UTC  CROP  P10 P10_c01.jpg scan_box=565,735,1185,881 size=700x165
2026-12-02 08:05:37 UTC  CROP  P11 P11_c01.jpg scan_box=302,888,379,980 size=586x700
2026-12-02 08:05:37 UTC  CROP  P13 P13_c01.jpg scan_box=425,988,698,1086 size=700x251
2026-12-02 08:05:37 UTC  CROP  P14 P14_c01.jpg scan_box=912,973,1213,1082 size=700x253
2026-12-02 08:05:38 UTC  CROP  P15 P15_c01.jpg scan_box=1291,1054,1414,1164 size=700x626
2026-12-02 08:05:38 UTC  CROP  P16 P16_c01.jpg scan_box=307,1225,509,1328 size=700x357
2026-12-02 08:05:39 UTC  CROP  P18 P18_c01.jpg scan_box=1341,1169,1644,1299 size=700x300
2026-12-02 08:05:39 UTC  CROP  P20 P20_c01.jpg scan_box=506,1301,734,1412 size=700x341
2026-12-02 08:05:39 UTC  CROP  P22 P22_c01.jpg scan_box=419,1440,577,1552 size=700x496
2026-12-02 08:05:40 UTC  CROP  P23 P23_c01.jpg scan_box=1448,1409,1611,1491 size=700x352
2026-12-02 08:05:40 UTC  CROP  P24 P24_c01.jpg scan_box=312,1545,820,1652 size=700x147
2026-12-02 08:05:41 UTC  CROP  P27 P27_c01.jpg scan_box=553,1931,956,2030 size=700x172
2026-12-02 08:05:41 UTC  CROP  P27 P27_c02.jpg scan_box=523,2105,953,2226 size=700x197
2026-12-02 08:05:41 UTC  CROP  P27 P27_c03.jpg scan_box=949,2108,1425,2229 size=700x178
2026-12-02 08:05:42 UTC  CROP  P28 P28_c01.jpg scan_box=378,2226,834,2325 size=700x152
2026-12-02 08:05:42 UTC  CROP  P29 P29_c01.jpg scan_box=693,2266,1055,2349 size=700x160
2026-12-02 08:07:17 UTC  READINGS  places=20 letters=40 seen_sha256=c3dc04d470b0ec97b65bd83c87d36720a8f445e925905d58befa37c40a53907f
2026-12-02 08:10:58 UTC  APPLY  places=20 changed=1 page_sha256=3a7cf2f2a88b5c639ff26888201d8beba3e8e9ba1f90a64bd39a27c85d10ebfa answers_sha256=cf656d70423514ac810ec1ad249ff83474a3648c0457ed49ad77553b3ca19bd8 unknown_commands=0
2026-12-02 08:10:59 UTC  DONE  all conditions hold
2026-12-02 08:12:22 UTC  DONE  all conditions hold
```
