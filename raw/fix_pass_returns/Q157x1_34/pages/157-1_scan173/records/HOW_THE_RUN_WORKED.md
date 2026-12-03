# How the run worked: Q157x1_34_157-1_173

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_34_157-1_173

Page: cote 157-1, scan 173. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:42 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=24
2026-12-03 15:30:15 UTC  CROP  P02 P02_c01.jpg scan_box=858,82,927,161 size=611x700
2026-12-03 15:30:15 UTC  CROP  P05 P05_c01.jpg scan_box=694,302,1046,394 size=700x183
2026-12-03 15:30:16 UTC  CROP  P07 P07_c01.jpg scan_box=3,375,231,459 size=700x258 on=page.jpg
2026-12-03 15:30:16 UTC  CROP  P10 P10_c01.jpg scan_box=487,622,760,753 size=700x336 on=G03
2026-12-03 15:30:16 UTC  CROP  P10 P10_c02.jpg scan_box=725,612,981,734 size=700x334 on=G03
2026-12-03 15:30:16 UTC  CROP  P12 P12_c01.jpg scan_box=499,917,727,1023 size=700x325 on=G03
2026-12-03 15:30:17 UTC  CROP  P12 P12_c02.jpg scan_box=780,876,1000,991 size=700x366 on=G03
2026-12-03 15:30:17 UTC  CROP  P14 P14_c01.jpg scan_box=290,1059,920,1189 size=700x144
2026-12-03 15:30:17 UTC  CROP  P15 P15_c01.jpg scan_box=1101,1002,1316,1096 size=700x306 on=G03
2026-12-03 15:30:18 UTC  CROP  P19 P19_c01.jpg scan_box=548,1590,936,1735 size=700x262
2026-12-03 15:30:18 UTC  CROP  P19 P19_c02.jpg scan_box=1014,1573,1242,1683 size=700x338
2026-12-03 15:30:18 UTC  CROP  P19 P19_c03.jpg scan_box=1282,1545,1640,1673 size=700x250
2026-12-03 15:30:19 UTC  CROP  P19 P19_c04.jpg scan_box=1059,1793,1481,1921 size=700x212
2026-12-03 15:30:19 UTC  CROP  P23 P23_c01.jpg scan_box=1011,2081,1379,2178 size=700x185
2026-12-03 15:31:21 UTC  CROP  P09 P09_c01.jpg scan_box=1354,439,1464,524 size=700x541 on=G03
2026-12-03 15:32:04 UTC  READINGS  places=14 letters=14 seen_sha256=2ce847406a462d3b3ca14ef98669165edc3f23beb461eda870f735d4c0133bdf
2026-12-03 15:33:49 UTC  CROP  P17 P17_c01.jpg scan_box=242,1281,323,1346 size=700x562
2026-12-03 15:33:49 UTC  CROP  P18 P18_c01.jpg scan_box=242,1339,324,1404 size=700x555
2026-12-03 15:33:49 UTC  CROP  P06 P06_c01.jpg scan_box=1228,285,1341,364 size=700x489
2026-12-03 15:33:49 UTC  CROP  P20 P20_c01.jpg scan_box=302,1884,526,1986 size=700x319 on=G05
2026-12-03 15:33:49 UTC  CROP  X01 X01_c01.jpg scan_box=721,2123,844,2209 size=700x489 on=G05
2026-12-03 15:34:37 UTC  CROP  X02 X02_c01.jpg scan_box=915,1175,1068,1298 size=700x563 on=G04
2026-12-03 15:36:16 UTC  APPLY  places=14 changed=15 page_sha256=2f5ab98ac90c07afe13d9e83e697b0d832ace60888ae2d31401f1316b711c808 answers_sha256=6688cb79da17740aa368a1f6c475f273b82cf5ce04d8c655f77e17792d421cc1 unknown_commands=0
2026-12-03 15:36:16 UTC  DONE-NOT-YET  2 missing
2026-12-03 15:36:29 UTC  CROP  P16 P16_c01.jpg scan_box=915,1175,1068,1298 size=700x563 on=G04
2026-12-03 15:36:30 UTC  CROP  P22 P22_c01.jpg scan_box=721,2123,844,2209 size=700x489 on=G05
2026-12-03 15:36:39 UTC  APPLY  places=14 changed=15 page_sha256=2f5ab98ac90c07afe13d9e83e697b0d832ace60888ae2d31401f1316b711c808 answers_sha256=6688cb79da17740aa368a1f6c475f273b82cf5ce04d8c655f77e17792d421cc1 unknown_commands=0
2026-12-03 15:36:39 UTC  DONE  all conditions hold
2026-12-03 15:58:58 UTC  DONE  all conditions hold
```
