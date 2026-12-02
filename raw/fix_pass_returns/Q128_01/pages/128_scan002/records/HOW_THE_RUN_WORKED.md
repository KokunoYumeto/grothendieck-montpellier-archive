# How the run worked: Q128_01_128_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_01_128_002

Page: cote 128, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: P12 (none (G04 x1.00)).

## The log

```
2026-12-02 12:43:29 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=16
2026-12-02 12:45:00 UTC  CROP  P01 P01_c01.jpg scan_box=219,96,558,196 size=700x206
2026-12-02 12:45:00 UTC  CROP  P04 P04_c01.jpg scan_box=739,412,1011,479 size=700x172
2026-12-02 12:45:00 UTC  CROP  P06 P06_c01.jpg scan_box=577,454,877,532 size=700x182
2026-12-02 12:45:01 UTC  CROP  P07 P07_c01.jpg scan_box=1505,469,1623,573 size=700x617
2026-12-02 12:45:01 UTC  CROP  P08 P08_c01.jpg scan_box=873,584,1072,704 size=700x422
2026-12-02 12:45:01 UTC  CROP  P11 P11_c01.jpg scan_box=1313,966,1578,1089 size=700x325
2026-12-02 12:45:01 UTC  CROP  P13 P13_c01.jpg scan_box=358,1345,700,1445 size=700x205
2026-12-02 12:45:01 UTC  CROP  P13 P13_c02.jpg scan_box=692,1441,924,1632 size=700x576
2026-12-02 12:45:02 UTC  CROP  P13 P13_c03.jpg scan_box=945,1798,1157,1892 size=700x310
2026-12-02 12:45:02 UTC  CROP  P14 P14_c01.jpg scan_box=961,1945,1181,2025 size=700x255
2026-12-02 12:45:02 UTC  CROP  P15 P15_c01.jpg scan_box=693,2011,959,2114 size=700x271
2026-12-02 12:45:03 UTC  CROP  P16 P16_c01.jpg scan_box=1351,2061,1658,2130 size=700x157
2026-12-02 12:46:50 UTC  CROP  P07 P07_c02.jpg scan_box=1293,420,1486,550 size=700x472
2026-12-02 12:46:52 UTC  CROP  P13 P13_c04.jpg scan_box=668,1359,1079,1444 size=700x145
2026-12-02 12:46:53 UTC  CROP  P13 P13_c05.jpg scan_box=1362,1415,1622,1487 size=700x194
2026-12-02 12:47:39 UTC  READINGS  places=12 letters=24 seen_sha256=9a0557b59de05d15b478a28b5fb8c73fbaae932dfc76996073cb37aef62ec19b
2026-12-02 12:49:27 UTC  CROP  P13 P13_c06.jpg scan_box=1194,1514,1290,1604 size=700x656
2026-12-02 12:51:24 UTC  APPLY  places=12 changed=6 page_sha256=a772bb33e940b9aa223f8528f34e8740e0507e76da6f1e85d9e967f7facf80df answers_sha256=777a3e05501248189293fd332a30e25dfe6fd46b87e9f4994d393252ee793089 unknown_commands=0
2026-12-02 12:51:24 UTC  DONE  all conditions hold
2026-12-02 13:28:26 UTC  DONE  all conditions hold
```
