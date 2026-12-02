# How the run worked: P78_07_78_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_07_78_035

Page: cote 78, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 08:30:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:03:53 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=19
2026-12-02 08:04:51 UTC  CROP  P01 P01_c01.jpg scan_box=305,62,529,140 size=700x244
2026-12-02 08:04:51 UTC  CROP  P03 P03_c01.jpg scan_box=1483,272,1645,359 size=700x376
2026-12-02 08:04:51 UTC  CROP  P07 P07_c01.jpg scan_box=1128,477,1657,632 size=700x205
2026-12-02 08:04:51 UTC  CROP  P08 P08_c01.jpg scan_box=1082,623,1179,703 size=700x577
2026-12-02 08:04:51 UTC  CROP  P08 P08_c02.jpg scan_box=1252,632,1350,706 size=700x529
2026-12-02 08:04:51 UTC  CROP  P10 P10_c01.jpg scan_box=631,1025,812,1144 size=700x460
2026-12-02 08:04:52 UTC  CROP  P10 P10_c02.jpg scan_box=826,1010,1141,1137 size=700x282
2026-12-02 08:04:52 UTC  CROP  P13 P13_c01.jpg scan_box=834,1518,1539,1631 size=700x112
2026-12-02 08:04:52 UTC  CROP  P14 P14_c01.jpg scan_box=326,1681,434,1752 size=700x460
2026-12-02 08:04:52 UTC  CROP  P15 P15_c01.jpg scan_box=654,1673,753,1770 size=700x686
2026-12-02 08:04:52 UTC  CROP  P15 P15_c02.jpg scan_box=915,1671,1031,1757 size=700x519
2026-12-02 08:04:52 UTC  CROP  P19 P19_c01.jpg scan_box=1107,2160,1162,2230 size=550x700
2026-12-02 08:05:32 UTC  READINGS  places=9 letters=18 seen_sha256=f0dc56fe3617d5de9d58ed7eeb07619e378ee71a86a979b1db1f3c57ed6f452c
2026-12-02 08:06:52 UTC  APPLY  places=9 changed=1 page_sha256=5696b5e28cf55aee81a0624dff6dc600f883121ba80bc23cfccb1df7021912d7 answers_sha256=b9d11f03b3bbd0db9c2c612b1b3fdba11881f6d0c017e47b16ad31595e11aafa unknown_commands=0
2026-12-02 08:06:52 UTC  DONE  all conditions hold
2026-12-02 08:30:34 UTC  DONE  all conditions hold
```
