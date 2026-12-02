# How the run worked: Q76_04_76_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_04_76_020

Page: cote 76, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:26:40 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=26
2026-12-02 11:28:32 UTC  CROP  P01 P01_c01.jpg scan_box=428,101,1031,202 size=700x117
2026-12-02 11:28:32 UTC  CROP  P02 P02_c01.jpg scan_box=1054,189,1629,250 size=700x74
2026-12-02 11:28:32 UTC  CROP  P03 P03_c01.jpg scan_box=343,248,608,341 size=700x246
2026-12-02 11:28:32 UTC  CROP  P04 P04_c01.jpg scan_box=725,346,905,413 size=700x261
2026-12-02 11:28:32 UTC  CROP  P05 P05_c01.jpg scan_box=1580,341,1649,414 size=662x700
2026-12-02 11:28:33 UTC  CROP  P06 P06_c01.jpg scan_box=1383,536,1548,619 size=700x352
2026-12-02 11:28:33 UTC  CROP  P07 P07_c01.jpg scan_box=666,720,1025,809 size=700x174
2026-12-02 11:28:33 UTC  CROP  P08 P08_c01.jpg scan_box=1003,790,1443,893 size=700x164
2026-12-02 11:28:33 UTC  CROP  P09 P09_c01.jpg scan_box=1468,777,1599,854 size=700x411
2026-12-02 11:28:33 UTC  CROP  P10 P10_c01.jpg scan_box=648,975,816,1056 size=700x338
2026-12-02 11:28:34 UTC  CROP  P11 P11_c01.jpg scan_box=576,1132,925,1292 size=700x321
2026-12-02 11:28:34 UTC  CROP  P12 P12_c01.jpg scan_box=1282,1383,1374,1503 size=537x700
2026-12-02 11:28:34 UTC  CROP  P13 P13_c01.jpg scan_box=1353,1422,1594,1525 size=700x299
2026-12-02 11:28:34 UTC  CROP  P14 P14_c01.jpg scan_box=216,1508,871,1655 size=700x157
2026-12-02 11:28:34 UTC  CROP  P16 P16_c01.jpg scan_box=697,1772,1386,1909 size=700x139
2026-12-02 11:28:34 UTC  CROP  P17 P17_c01.jpg scan_box=315,1900,398,1984 size=692x700
2026-12-02 11:28:35 UTC  CROP  P19 P19_c01.jpg scan_box=932,1709,1280,1806 size=700x195
2026-12-02 11:28:35 UTC  CROP  P21 P21_c01.jpg scan_box=593,1992,945,2075 size=700x165 on=G06
2026-12-02 11:28:35 UTC  CROP  P22 P22_c01.jpg scan_box=799,2033,1005,2125 size=700x313 on=G06
2026-12-02 11:28:35 UTC  CROP  P24 P24_c01.jpg scan_box=552,2115,704,2217 size=700x470
2026-12-02 11:28:35 UTC  CROP  P26 P26_c01.jpg scan_box=733,2236,1079,2346 size=700x223
2026-12-02 11:28:36 UTC  CROP  P27 P27_c01.jpg scan_box=1096,1131,1562,1238 size=700x161 on=G03
2026-12-02 11:28:36 UTC  CROP  P27 P27_c02.jpg scan_box=1312,1109,1643,1432 size=700x683 on=G04
2026-12-02 11:28:36 UTC  CROP  P30 P30_c01.jpg scan_box=1338,2144,1598,2270 size=700x339 on=G06
2026-12-02 11:28:36 UTC  CROP  P31 P31_c01.jpg scan_box=1338,2144,1598,2270 size=700x339 on=G06
2026-12-02 11:30:25 UTC  READINGS  places=24 letters=45 seen_sha256=28432978722bc8c53e22f4febb57a331383edbc9af93f19f3beaf19ef7898b03
2026-12-02 11:31:02 UTC  CROP  P01 P01_c02.jpg scan_box=613,100,772,201 size=700x445
2026-12-02 11:31:02 UTC  CROP  P30 P30_c02.jpg scan_box=1340,2140,1608,2301 size=700x421 on=G06
2026-12-02 11:31:02 UTC  CROP  P31 P31_c02.jpg scan_box=48,1528,126,1694 size=329x700 on=G05
2026-12-02 11:36:04 UTC  APPLY  places=24 changed=15 page_sha256=ea267f8eaad4af47033e641e23999ba4052c39333fc2b6ad68754fdb51639fe5 answers_sha256=91262aa8a5dcab0b00d05a2512a3e39b24465b6e77c2dfab5af2f172cbfc0ae0 unknown_commands=0
2026-12-02 11:36:04 UTC  DONE  all conditions hold
2026-12-02 12:05:24 UTC  DONE  all conditions hold
2026-12-02 12:11:12 UTC  DONE  all conditions hold
```
