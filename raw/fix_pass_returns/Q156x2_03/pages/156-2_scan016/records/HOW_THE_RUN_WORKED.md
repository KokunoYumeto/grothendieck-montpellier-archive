# How the run worked: Q156x2_03_156-2_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_03_156-2_016

Page: cote 156-2, scan 16. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:36 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=28
2026-12-03 15:38:24 UTC  CROP  P01 P01_c01.jpg scan_box=217,72,535,173 size=700x222
2026-12-03 15:38:24 UTC  CROP  P04 P04_c01.jpg scan_box=730,475,1327,574 size=700x116
2026-12-03 15:38:25 UTC  CROP  P07 P07_c01.jpg scan_box=791,561,1171,682 size=700x223
2026-12-03 15:38:25 UTC  CROP  P08 P08_c01.jpg scan_box=1111,561,1263,664 size=700x474
2026-12-03 15:38:26 UTC  CROP  P09 P09_c01.jpg scan_box=287,755,405,826 size=700x421
2026-12-03 15:38:26 UTC  CROP  P11 P11_c01.jpg scan_box=1053,635,1473,775 size=700x233
2026-12-03 15:38:27 UTC  CROP  P13 P13_c01.jpg scan_box=751,1044,1137,1178 size=700x243
2026-12-03 15:38:27 UTC  CROP  P14 P14_c01.jpg scan_box=1175,977,1599,1209 size=700x383
2026-12-03 15:38:27 UTC  CROP  P16 P16_c01.jpg scan_box=243,1534,630,1640 size=700x192 on=M01
2026-12-03 15:38:28 UTC  CROP  P18 P18_c01.jpg scan_box=941,1633,1173,1727 size=700x284
2026-12-03 15:38:28 UTC  CROP  P20 P20_c01.jpg scan_box=414,1908,838,1992 size=700x139
2026-12-03 15:38:28 UTC  CROP  P21 P21_c01.jpg scan_box=1014,1841,1257,1942 size=700x291
2026-12-03 15:38:29 UTC  CROP  P22 P22_c01.jpg scan_box=1282,1784,1592,1896 size=700x253
2026-12-03 15:38:29 UTC  CROP  P23 P23_c01.jpg scan_box=394,2061,846,2167 size=700x164 on=G04
2026-12-03 15:38:29 UTC  CROP  P24 P24_c01.jpg scan_box=1067,2004,1288,2107 size=700x326
2026-12-03 15:38:29 UTC  CROP  P27 P27_c01.jpg scan_box=789,2211,1231,2310 size=700x157
2026-12-03 15:38:30 UTC  CROP  P29 P29_c01.jpg scan_box=16,1163,316,1731 size=370x700
2026-12-03 15:38:30 UTC  CROP  P29 P29_c02.jpg scan_box=17,1265,315,1582 size=658x700
2026-12-03 15:41:41 UTC  CROP  P30 P30_c01.jpg scan_box=1269,1331,1643,1487 size=700x292 on=M02
2026-12-03 15:42:33 UTC  READINGS  places=17 letters=34 seen_sha256=4fc8b7d15417574daa2965f7702eaf15de13f68887c12c2d8c169e4585fe5e30
2026-12-03 15:45:18 UTC  CROP  X01 X01_c01.jpg scan_box=1209,2186,1593,2338 size=700x277 on=G04
2026-12-03 15:45:18 UTC  CROP  X02 X02_c01.jpg scan_box=1182,1371,1597,1512 size=700x238 on=M02
2026-12-03 15:50:25 UTC  APPLY  places=17 changed=7 page_sha256=abe51fab15386ba32cb81de017eda324354aac462f6ca2bfb5ebffabd559b7ba answers_sha256=0b75e173d71ff1d2eabd07ec30a8b330e2b28df9177ad1674d77642e65523bd3 unknown_commands=0
2026-12-03 15:50:25 UTC  DONE  all conditions hold
2026-12-03 15:56:37 UTC  DONE  all conditions hold
```
