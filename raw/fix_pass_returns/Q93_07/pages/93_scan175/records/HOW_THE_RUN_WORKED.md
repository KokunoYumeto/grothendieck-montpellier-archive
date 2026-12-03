# How the run worked: Q93_07_93_175

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_07_93_175

Page: cote 93, scan 175. Written by tools/done.py from out/progress.log, 2026-12-03 08:48:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:36:44 UTC  PLACES  places=20 pictures=7 his=0 placed_by_map=25
2026-12-03 08:37:57 UTC  CROP  P01 P01_c01.jpg scan_box=1185,31,1536,142 size=700x221
2026-12-03 08:37:58 UTC  CROP  P02 P02_c01.jpg scan_box=1038,183,1231,253 size=700x254
2026-12-03 08:37:58 UTC  CROP  P03 P03_c01.jpg scan_box=750,256,862,328 size=700x450
2026-12-03 08:37:58 UTC  CROP  P08 P08_c01.jpg scan_box=332,734,961,838 size=700x116
2026-12-03 08:37:58 UTC  CROP  P09 P09_c01.jpg scan_box=1208,755,1442,840 size=700x254
2026-12-03 08:37:58 UTC  CROP  P10 P10_c01.jpg scan_box=1474,753,1611,853 size=700x511
2026-12-03 08:37:58 UTC  CROP  P11 P11_c01.jpg scan_box=559,857,712,940 size=700x380
2026-12-03 08:37:58 UTC  CROP  P12 P12_c01.jpg scan_box=337,1007,459,1110 size=700x591
2026-12-03 08:37:59 UTC  CROP  P13 P13_c01.jpg scan_box=796,1033,1017,1122 size=700x282
2026-12-03 08:37:59 UTC  CROP  P13 P13_c02.jpg scan_box=1207,1012,1313,1077 size=700x429 on=G03
2026-12-03 08:37:59 UTC  CROP  P15 P15_c01.jpg scan_box=1470,1057,1620,1147 size=700x420
2026-12-03 08:37:59 UTC  CROP  P16 P16_c01.jpg scan_box=899,1173,1077,1237 size=700x252
2026-12-03 08:37:59 UTC  CROP  P17 P17_c01.jpg scan_box=1110,1188,1476,1259 size=700x136
2026-12-03 08:37:59 UTC  CROP  P20 P20_c01.jpg scan_box=565,1310,1473,1478 size=700x130
2026-12-03 08:38:00 UTC  CROP  P20 P20_c02.jpg scan_box=595,1447,955,1767 size=700x622
2026-12-03 08:38:00 UTC  CROP  P21 P21_c01.jpg scan_box=1198,1657,1288,1798 size=447x700
2026-12-03 08:38:00 UTC  CROP  P21 P21_c02.jpg scan_box=1328,1639,1612,1790 size=700x372
2026-12-03 08:38:00 UTC  CROP  P23 P23_c01.jpg scan_box=1104,1823,1195,1887 size=700x492
2026-12-03 08:38:00 UTC  CROP  P25 P25_c01.jpg scan_box=676,1972,1031,2069 size=700x191
2026-12-03 08:38:00 UTC  CROP  P26 P26_c01.jpg scan_box=16,260,300,458 size=700x488
2026-12-03 08:38:01 UTC  CROP  P26 P26_c02.jpg scan_box=16,456,405,764 size=700x554
2026-12-03 08:38:01 UTC  CROP  P26 P26_c03.jpg scan_box=16,731,387,1109 size=687x700
2026-12-03 08:38:01 UTC  CROP  P27 P27_c01.jpg scan_box=17,1211,274,1360 size=700x406
2026-12-03 08:38:01 UTC  CROP  P28 P28_c01.jpg scan_box=17,1463,380,1755 size=700x563
2026-12-03 08:38:01 UTC  CROP  P28 P28_c02.jpg scan_box=18,1614,587,1951 size=700x415
2026-12-03 08:39:01 UTC  CROP  P26 P26_c04.jpg scan_box=16,695,408,991 size=700x529
2026-12-03 08:39:01 UTC  CROP  P28 P28_c03.jpg scan_box=215,1556,588,1758 size=700x379
2026-12-03 08:39:57 UTC  READINGS  places=20 letters=40 seen_sha256=fd10e27e04ff10cacf28ad6c58ef529c339a53991b82b5bd74e756b4752e0354
2026-12-03 08:47:07 UTC  APPLY-STOPPED  rows P20 and P27 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:48:14 UTC  APPLY  places=20 changed=8 page_sha256=586b7c156af48499d76c41a393c7da3054077045c74b39821a4ba3024b50aa09 answers_sha256=192ab9cdc81c81baca6725bad3347182613b4d69f8a2bea9eaca29698e7246e2 unknown_commands=0
2026-12-03 08:48:14 UTC  DONE  all conditions hold
```
