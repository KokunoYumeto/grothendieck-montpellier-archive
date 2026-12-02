# How the run worked: Q156x5s_01_156-5_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_01_156-5_003

Page: cote 156-5, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 15:51:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 5 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:46:34 UTC  PLACES  places=17 pictures=6 his=8 placed_by_map=35
2026-12-02 15:47:31 UTC  CROP  P03 P03_c01.jpg scan_box=954,212,1057,263 size=700x347
2026-12-02 15:47:31 UTC  CROP  P05 P05_c01.jpg scan_box=288,474,545,548 size=700x202
2026-12-02 15:47:31 UTC  CROP  P06 P06_c01.jpg scan_box=829,551,1011,651 size=700x385
2026-12-02 15:47:31 UTC  CROP  P07 P07_c01.jpg scan_box=775,649,994,725 size=700x243
2026-12-02 15:47:32 UTC  CROP  P07 P07_c02.jpg scan_box=1118,653,1267,739 size=700x404
2026-12-02 15:47:32 UTC  CROP  P08 P08_c01.jpg scan_box=363,741,622,810 size=700x186
2026-12-02 15:47:32 UTC  CROP  P09 P09_c01.jpg scan_box=813,807,987,866 size=700x237
2026-12-02 15:47:32 UTC  CROP  P10 P10_c01.jpg scan_box=993,796,1400,864 size=700x117
2026-12-02 15:47:32 UTC  CROP  P11 P11_c01.jpg scan_box=834,865,929,930 size=700x479
2026-12-02 15:47:32 UTC  CROP  P12 P12_c01.jpg scan_box=1137,924,1240,986 size=700x421
2026-12-02 15:47:32 UTC  CROP  P13 P13_c01.jpg scan_box=1473,913,1631,982 size=700x306
2026-12-02 15:47:33 UTC  CROP  P14 P14_c01.jpg scan_box=553,1011,745,1092 size=700x295
2026-12-02 15:47:33 UTC  CROP  P15 P15_c01.jpg scan_box=766,1022,863,1084 size=700x447
2026-12-02 15:47:33 UTC  CROP  P16 P16_c01.jpg scan_box=903,1002,1330,1090 size=700x144
2026-12-02 15:47:33 UTC  CROP  P16 P16_c02.jpg scan_box=1324,986,1581,1142 size=700x425
2026-12-02 15:47:33 UTC  CROP  P17 P17_c01.jpg scan_box=1121,1306,1653,1434 size=700x168
2026-12-02 15:47:34 UTC  CROP  P24 P24_c01.jpg scan_box=908,1635,1012,1700 size=700x438
2026-12-02 15:47:34 UTC  CROP  P30 P30_c01.jpg scan_box=440,1947,546,2028 size=700x535
2026-12-02 15:47:34 UTC  CROP  P33 P33_c01.jpg scan_box=1395,2021,1594,2078 size=700x201
2026-12-02 15:49:04 UTC  READINGS  places=17 letters=29 seen_sha256=0013a8b3fd68c0fcf812d4f0b834e144019db3553de07d2a7dc9c913af5abed8
2026-12-02 15:50:02 UTC  CROP  P16 P16_c03.jpg scan_box=1201,1002,1317,1066 size=700x386
2026-12-02 15:50:03 UTC  CROP  P27 P27_c01.jpg scan_box=971,1721,1229,1814 size=700x252
2026-12-02 15:51:34 UTC  APPLY  places=17 changed=8 page_sha256=c86afe11a7bf1e31a6a302bcd9def752351d4bdbb7113c2e48ce432d6c326d3d answers_sha256=49322bcce3ac2f820973020cee95586a9a703e19f34ef9cf0006bfa82a2dfee7 unknown_commands=0
2026-12-02 15:51:34 UTC  DONE  all conditions hold
```
