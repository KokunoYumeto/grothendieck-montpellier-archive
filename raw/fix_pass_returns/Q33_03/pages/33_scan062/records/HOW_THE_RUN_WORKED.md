# How the run worked: Q33_03_33_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_03_33_062

Page: cote 33, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:54:05 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=23
2026-12-02 11:56:25 UTC  CROP  P01 P01_c01.jpg scan_box=256,181,530,269 size=700x225
2026-12-02 11:56:25 UTC  CROP  P02 P02_c01.jpg scan_box=871,303,1086,384 size=700x264
2026-12-02 11:56:25 UTC  CROP  P04 P04_c01.jpg scan_box=1272,476,1576,551 size=700x173
2026-12-02 11:56:25 UTC  CROP  P05 P05_c01.jpg scan_box=250,633,369,687 size=700x318
2026-12-02 11:56:26 UTC  CROP  P07 P07_c01.jpg scan_box=522,614,610,674 size=700x477
2026-12-02 11:56:26 UTC  CROP  P08 P08_c01.jpg scan_box=1006,576,1360,672 size=700x190
2026-12-02 11:56:26 UTC  CROP  P09 P09_c01.jpg scan_box=905,799,986,867 size=700x588
2026-12-02 11:56:26 UTC  CROP  P10 P10_c01.jpg scan_box=1103,888,1389,980 size=700x225
2026-12-02 11:56:27 UTC  CROP  P10 P10_c02.jpg scan_box=256,1026,521,1106 size=700x211
2026-12-02 11:56:27 UTC  CROP  P11 P11_c01.jpg scan_box=1471,964,1613,1090 size=700x621 on=page.jpg
2026-12-02 11:56:27 UTC  CROP  P12 P12_c01.jpg scan_box=648,1105,905,1206 size=700x275
2026-12-02 11:56:27 UTC  CROP  P13 P13_c01.jpg scan_box=810,1244,1027,1318 size=700x239 on=G04
2026-12-02 11:56:27 UTC  CROP  P14 P14_c01.jpg scan_box=1283,1309,1564,1391 size=700x204
2026-12-02 11:56:28 UTC  CROP  P15 P15_c01.jpg scan_box=136,1483,402,1809 size=571x700 on=G05
2026-12-02 11:56:28 UTC  CROP  P16 P16_c01.jpg scan_box=474,1650,680,1768 size=700x401
2026-12-02 11:56:29 UTC  CROP  P16 P16_c02.jpg scan_box=873,1644,1287,1754 size=700x186
2026-12-02 11:56:29 UTC  CROP  P17 P17_c01.jpg scan_box=692,1826,962,1930 size=700x270
2026-12-02 11:56:29 UTC  CROP  P17 P17_c02.jpg scan_box=995,1815,1374,1936 size=700x223
2026-12-02 11:56:29 UTC  CROP  P19 P19_c01.jpg scan_box=711,1959,800,2041 size=700x645
2026-12-02 11:56:29 UTC  CROP  P20 P20_c01.jpg scan_box=1040,1950,1189,2055 size=700x493
2026-12-02 11:56:30 UTC  CROP  P22 P22_c01.jpg scan_box=1491,1933,1719,2032 size=700x304 on=page.jpg
2026-12-02 11:58:34 UTC  READINGS  places=18 letters=36 seen_sha256=5cb43c4409a73895dd0d82984f0c227af09f78ed485420854b354c250fe23b3d
2026-12-02 12:00:06 UTC  CROP  X01 X01_c01.jpg scan_box=429,792,783,923 size=700x259 on=G03
2026-12-02 12:01:12 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 12:01:35 UTC  APPLY  places=18 changed=11 page_sha256=f9541a73443e85bbe5c2e7c21be5516fbaeeb1b48681257678fea6747d713faa answers_sha256=25df76b3c0939ebcfc7df80b8b2eaa9c8b102f8e6c31173afed2e440ab0141f9 unknown_commands=0
2026-12-02 12:01:36 UTC  DONE  all conditions hold
2026-12-02 12:09:02 UTC  DONE  all conditions hold
```
