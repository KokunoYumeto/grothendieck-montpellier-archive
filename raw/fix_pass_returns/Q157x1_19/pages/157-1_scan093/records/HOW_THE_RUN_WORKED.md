# How the run worked: Q157x1_19_157-1_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_19_157-1_093

Page: cote 157-1, scan 93. Written by tools/done.py from out/progress.log, 2026-12-03 18:19:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:13:12 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=10
2026-12-03 18:14:15 UTC  CROP  P02 P02_c01.jpg scan_box=512,347,638,452 size=700x583
2026-12-03 18:14:16 UTC  CROP  P02 P02_c02.jpg scan_box=886,315,1244,428 size=700x221
2026-12-03 18:14:16 UTC  CROP  P03 P03_c01.jpg scan_box=253,551,530,633 size=700x207
2026-12-03 18:14:16 UTC  CROP  P04 P04_c01.jpg scan_box=542,754,946,866 size=700x194
2026-12-03 18:14:16 UTC  CROP  P04 P04_c02.jpg scan_box=947,711,1368,834 size=700x205
2026-12-03 18:14:16 UTC  CROP  P07 P07_c01.jpg scan_box=834,1214,1452,1327 size=700x128
2026-12-03 18:14:16 UTC  CROP  P09 P09_c01.jpg scan_box=898,1691,1204,1826 size=700x309
2026-12-03 18:14:17 UTC  CROP  P10 P10_c01.jpg scan_box=1144,1869,1628,1989 size=700x174
2026-12-03 18:14:17 UTC  CROP  P11 P11_c01.jpg scan_box=15,450,530,1129 size=531x700 on=page.jpg
2026-12-03 18:14:17 UTC  CROP  P11 P11_c02.jpg scan_box=335,279,822,738 size=700x660 on=page.jpg
2026-12-03 18:14:17 UTC  CROP  P12 P12_c01.jpg scan_box=1338,161,1664,554 size=581x700 on=G01
2026-12-03 18:14:17 UTC  CROP  P13 P13_c01.jpg scan_box=1430,491,1663,893 size=406x700 on=G01
2026-12-03 18:15:54 UTC  READINGS  places=9 letters=9 seen_sha256=c6b020aa674d2cd3049cec079594a6ba2b403f9961a26cf98ce39b5e320d8f3f
2026-12-03 18:17:24 UTC  CROP  P11 P11_c03.jpg scan_box=124,865,305,1009 size=700x557 on=M01
2026-12-03 18:17:24 UTC  CROP  X01 X01_c01.jpg scan_box=511,736,598,773 size=700x298 on=G01
2026-12-03 18:19:07 UTC  APPLY  places=9 changed=8 page_sha256=762e69568974015d93633af74a34b54867b94cac7b7261a50ff723cfdb4d5459 answers_sha256=299d0b3dfdc52c722fb7debacb0705eb620c4c699f75ef602e19ee2f5b31dcbe unknown_commands=0
2026-12-03 18:19:07 UTC  DONE  all conditions hold
```
