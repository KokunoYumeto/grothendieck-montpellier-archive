# How the run worked: Q158_01_158_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_01_158_007

Page: cote 158, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 13:34:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: X01 (none (G01 x0.89)).

## The log

```
2026-12-02 13:19:18 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=24
2026-12-02 13:21:12 UTC  CROP  P01 P01_c01.jpg scan_box=1200,78,1496,144 size=700x156
2026-12-02 13:21:13 UTC  CROP  P05 P05_c01.jpg scan_box=385,361,872,509 size=700x213
2026-12-02 13:21:13 UTC  CROP  P05 P05_c02.jpg scan_box=941,349,1111,489 size=700x576
2026-12-02 13:21:14 UTC  CROP  P06 P06_c01.jpg scan_box=1330,366,1476,449 size=700x398
2026-12-02 13:21:14 UTC  CROP  P07 P07_c01.jpg scan_box=480,505,617,589 size=700x429
2026-12-02 13:21:15 UTC  CROP  P09 P09_c01.jpg scan_box=175,620,339,747 size=700x542
2026-12-02 13:21:15 UTC  CROP  P10 P10_c01.jpg scan_box=496,632,663,738 size=700x444
2026-12-02 13:21:16 UTC  CROP  P12 P12_c01.jpg scan_box=827,897,972,1010 size=700x546
2026-12-02 13:21:16 UTC  CROP  P12 P12_c02.jpg scan_box=1160,1104,1424,1196 size=700x244
2026-12-02 13:21:17 UTC  CROP  P13 P13_c01.jpg scan_box=207,1368,373,1509 size=700x595
2026-12-02 13:21:17 UTC  CROP  P13 P13_c02.jpg scan_box=594,1346,688,1460 size=577x700
2026-12-02 13:21:18 UTC  CROP  P16 P16_c01.jpg scan_box=458,1614,628,1694 size=700x329
2026-12-02 13:21:18 UTC  CROP  P18 P18_c01.jpg scan_box=640,1705,867,1842 size=700x422
2026-12-02 13:21:18 UTC  CROP  P18 P18_c02.jpg scan_box=1095,1666,1677,1881 size=700x259
2026-12-02 13:21:19 UTC  CROP  P20 P20_c01.jpg scan_box=942,1913,1051,1985 size=700x462
2026-12-02 13:21:19 UTC  CROP  P23 P23_c01.jpg scan_box=221,2127,399,2258 size=700x515
2026-12-02 13:21:20 UTC  CROP  P24 P24_c01.jpg scan_box=1128,2060,1297,2184 size=700x514
2026-12-02 13:21:20 UTC  CROP  P24 P24_c02.jpg scan_box=1114,2168,1344,2329 size=700x490
2026-12-02 13:21:21 UTC  CROP  P25 P25_c01.jpg scan_box=761,20,878,108 size=700x526
2026-12-02 13:23:21 UTC  READINGS  places=14 letters=27 seen_sha256=6fda939bbbe5bcd73f04db706ee0b3b3d4d4ac1b3c52d5f3cb0c72226b484793
2026-12-02 13:32:39 UTC  APPLY  places=14 changed=10 page_sha256=63cb69721c38468bf24532cb5481f1c7a2dd710dde81505e8c7eb0eb5fdcf6f7 answers_sha256=4b524adc843a40a38830a9085024de1fa311e8384869984ff086dadca33a5024 unknown_commands=1
2026-12-02 13:32:39 UTC  DONE  all conditions hold
2026-12-02 13:34:40 UTC  DONE  all conditions hold
```
