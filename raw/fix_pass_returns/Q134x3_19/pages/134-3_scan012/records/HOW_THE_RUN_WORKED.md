# How the run worked: Q134x3_19_134-3_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x3_19_134-3_012

Page: cote 134-3, scan 12. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 1 |

Changed without a close-up: X04 (none (G07 x1.00)).

## The log

```
2026-12-03 15:41:49 UTC  PLACES  places=11 pictures=8 his=0 placed_by_map=29
2026-12-03 15:42:48 UTC  CROP  P06 P06_c01.jpg scan_box=750,689,814,741 size=700x569
2026-12-03 15:42:48 UTC  CROP  P10 P10_c01.jpg scan_box=1513,850,1603,908 size=700x451
2026-12-03 15:42:49 UTC  CROP  P11 P11_c01.jpg scan_box=346,972,419,1025 size=700x508
2026-12-03 15:42:49 UTC  CROP  P12 P12_c01.jpg scan_box=1248,1077,1314,1129 size=700x552
2026-12-03 15:42:49 UTC  CROP  P13 P13_c01.jpg scan_box=874,1130,1024,1187 size=700x266
2026-12-03 15:42:50 UTC  CROP  P14 P14_c01.jpg scan_box=1013,1134,1113,1190 size=700x392
2026-12-03 15:42:50 UTC  CROP  P16 P16_c01.jpg scan_box=871,1240,932,1290 size=700x574
2026-12-03 15:42:50 UTC  CROP  P21 P21_c01.jpg scan_box=1346,1545,1669,1612 size=700x145
2026-12-03 15:42:50 UTC  CROP  P22 P22_c01.jpg scan_box=1365,1602,1519,1662 size=700x273
2026-12-03 15:42:50 UTC  CROP  P24 P24_c01.jpg scan_box=1240,1979,1297,2032 size=700x651
2026-12-03 15:42:51 UTC  CROP  P28 P28_c01.jpg scan_box=1365,2133,1491,2189 size=700x311
2026-12-03 15:44:42 UTC  READINGS  places=11 letters=11 seen_sha256=56c55111e3f52eab4dfb6647ffba661cd441e1b9ef578dfc341beb7a4953aef7
2026-12-03 15:48:27 UTC  CROP  X05 X05_c01.jpg scan_box=1465,1873,1679,1926 size=700x173 on=G07
2026-12-03 15:48:27 UTC  CROP  X03 X03_c01.jpg scan_box=803,1746,849,1816 size=460x700 on=G06
2026-12-03 15:48:27 UTC  CROP  X02 X02_c01.jpg scan_box=444,1296,526,1342 size=700x393 on=G05
2026-12-03 15:54:42 UTC  APPLY  places=11 changed=16 page_sha256=80f8c9fbccd8cb70874b77c58e867aaf5a2afa63820d8153681d62477850f44b answers_sha256=8469a3370729ddacb45890d2e99f53b9f2bb49d585239fceeb27ad1fbc53a92c unknown_commands=0
2026-12-03 15:54:42 UTC  DONE  all conditions hold
2026-12-03 15:55:22 UTC  DONE  all conditions hold
```
