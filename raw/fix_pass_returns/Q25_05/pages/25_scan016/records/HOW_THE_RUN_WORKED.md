# How the run worked: Q25_05_25_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_05_25_016

Page: cote 25, scan 16. Written by tools/done.py from out/progress.log, 2026-12-03 18:14:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P07 (none (G01 x1.00)).

## The log

```
2026-12-03 18:10:02 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=17
2026-12-03 18:10:42 UTC  CROP  P01 P01_c01.jpg scan_box=1035,235,1104,310 size=644x700
2026-12-03 18:10:42 UTC  CROP  P02 P02_c01.jpg scan_box=1480,235,1578,314 size=700x564
2026-12-03 18:10:42 UTC  CROP  P03 P03_c01.jpg scan_box=1335,309,1394,387 size=529x700
2026-12-03 18:10:42 UTC  CROP  P04 P04_c01.jpg scan_box=359,365,442,444 size=700x666
2026-12-03 18:10:42 UTC  CROP  P05 P05_c01.jpg scan_box=972,395,1333,478 size=700x161
2026-12-03 18:10:43 UTC  CROP  P05 P05_c02.jpg scan_box=1302,397,1573,470 size=700x189
2026-12-03 18:10:43 UTC  CROP  P06 P06_c01.jpg scan_box=763,534,970,590 size=700x189
2026-12-03 18:10:43 UTC  CROP  P10 P10_c01.jpg scan_box=246,744,389,819 size=700x367
2026-12-03 18:10:43 UTC  CROP  P12 P12_c01.jpg scan_box=242,1239,340,1300 size=700x436
2026-12-03 18:10:43 UTC  CROP  P16 P16_c01.jpg scan_box=860,1463,943,1541 size=700x658
2026-12-03 18:10:44 UTC  CROP  P18 P18_c01.jpg scan_box=22,458,256,779 size=510x700 on=page.jpg
2026-12-03 18:11:41 UTC  READINGS  places=10 letters=10 seen_sha256=9ebaa412d65da752b1ce222f4bb4fd136dc15d02d25cebca0dfdab7dc4e68bd2
2026-12-03 18:13:08 UTC  CROP  X02 X02_c01.jpg scan_box=317,978,450,1019 size=700x216 on=G03
2026-12-03 18:14:21 UTC  APPLY  places=10 changed=11 page_sha256=720b408f027f0b7b22858d15c29216b5623c8c94af2a90fc350c54c771644158 answers_sha256=b2f5553119a0df0fabe603f6115272948cfdefb2806c1de012359cf55a629206 unknown_commands=0
2026-12-03 18:14:21 UTC  DONE  all conditions hold
```
