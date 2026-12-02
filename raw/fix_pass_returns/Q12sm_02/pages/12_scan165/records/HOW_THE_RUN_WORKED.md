# How the run worked: Q12sm_02_12_165

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12sm_02_12_165

Page: cote 12, scan 165. Written by tools/done.py from out/progress.log, 2026-12-02 15:42:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: P10 (none (G02 x0.67)).

## The log

```
2026-12-02 15:35:32 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=31
2026-12-02 15:36:50 UTC  CROP  P01 P01_c01.jpg scan_box=326,34,865,146 size=700x145
2026-12-02 15:36:50 UTC  CROP  P04 P04_c01.jpg scan_box=292,550,396,651 size=700x680
2026-12-02 15:36:50 UTC  CROP  P11 P11_c01.jpg scan_box=610,739,1445,876 size=700x115 on=G03
2026-12-02 15:36:50 UTC  CROP  P12 P12_c01.jpg scan_box=1024,822,1663,1052 size=700x252 on=G03
2026-12-02 15:36:51 UTC  CROP  P13 P13_c01.jpg scan_box=1419,1002,1628,1095 size=700x311 on=G03
2026-12-02 15:36:51 UTC  CROP  P14 P14_c01.jpg scan_box=534,873,783,1028 size=700x436
2026-12-02 15:36:51 UTC  CROP  P14 P14_c02.jpg scan_box=120,954,336,1136 size=700x590
2026-12-02 15:36:51 UTC  CROP  P20 P20_c01.jpg scan_box=271,1449,401,1539 size=700x485
2026-12-02 15:36:51 UTC  CROP  P21 P21_c01.jpg scan_box=1105,1363,1328,1480 size=700x367
2026-12-02 15:36:52 UTC  CROP  P22 P22_c01.jpg scan_box=1450,1365,1551,1439 size=700x513
2026-12-02 15:36:52 UTC  CROP  P27 P27_c01.jpg scan_box=1379,1793,1696,1871 size=700x172
2026-12-02 15:36:52 UTC  CROP  P28 P28_c01.jpg scan_box=1532,1904,1633,1981 size=700x534
2026-12-02 15:36:52 UTC  CROP  P29 P29_c01.jpg scan_box=501,2050,619,2137 size=700x516
2026-12-02 15:36:53 UTC  CROP  P30 P30_c01.jpg scan_box=695,2025,1090,2120 size=700x168
2026-12-02 15:38:52 UTC  READINGS  places=13 letters=13 seen_sha256=04235eab07db9ff08533883f85f7a4d045cb6f0e9c83eb85926bba55a410dc54
2026-12-02 15:40:35 UTC  CROP  P14 P14_c03.jpg scan_box=571,889,764,1085 size=689x700
2026-12-02 15:40:36 UTC  CROP  X01 X01_c01.jpg scan_box=808,536,940,613 size=700x408 on=G02
2026-12-02 15:40:36 UTC  CROP  X03 X03_c01.jpg scan_box=399,1838,517,1933 size=700x564 on=G04
2026-12-02 15:42:44 UTC  APPLY  places=13 changed=8 page_sha256=23267117b85535ce99d639e0b5a02201a92241e90187a6a050a7207395c62b02 answers_sha256=d065e1b78c3333ff6c3f346eb155793d3bd6279c93e725853b0d9b99803bafa7 unknown_commands=0
2026-12-02 15:42:44 UTC  DONE  all conditions hold
```
