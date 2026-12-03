# How the run worked: Q157x1_20_157-1_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_20_157-1_101

Page: cote 157-1, scan 101. Written by tools/done.py from out/progress.log, 2026-12-03 16:30:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:07:10 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=24
2026-12-03 16:08:59 UTC  CROP  P01 P01_c01.jpg scan_box=224,385,477,491 size=700x293
2026-12-03 16:08:59 UTC  CROP  P11 P11_c01.jpg scan_box=225,1103,366,1194 size=700x452
2026-12-03 16:08:59 UTC  CROP  P13 P13_c01.jpg scan_box=918,1107,1075,1213 size=700x473
2026-12-03 16:09:00 UTC  CROP  P14 P14_c01.jpg scan_box=1294,1096,1385,1172 size=700x585
2026-12-03 16:09:00 UTC  CROP  P18 P18_c01.jpg scan_box=1001,1352,1275,1464 size=700x286
2026-12-03 16:09:00 UTC  CROP  P19 P19_c01.jpg scan_box=443,1528,531,1613 size=700x676
2026-12-03 16:09:00 UTC  CROP  P21 P21_c01.jpg scan_box=545,1788,687,1885 size=700x478 on=G03
2026-12-03 16:09:00 UTC  CROP  P23 P23_c01.jpg scan_box=1404,1818,1495,1892 size=700x569
2026-12-03 16:09:01 UTC  CROP  P24 P24_c01.jpg scan_box=1131,1871,1665,2014 size=700x187
2026-12-03 16:09:01 UTC  CROP  P24 P24_c02.jpg scan_box=1051,2005,1291,2133 size=700x373
2026-12-03 16:09:01 UTC  CROP  P24 P24_c03.jpg scan_box=1384,2075,1590,2199 size=700x421
2026-12-03 16:11:06 UTC  READINGS  places=9 letters=9 seen_sha256=73a42f1eb5c5c49cd7f6d07fd64c9104b3f8b00fbe18cc97f95296edadba5d11
2026-12-03 16:12:51 UTC  CROP  X01 X01_c01.jpg scan_box=1350,1330,1489,1428 size=700x494 on=G02
2026-12-03 16:14:58 UTC  APPLY  places=9 changed=7 page_sha256=b47d59cca0ffaa97c6f52303ebd858654ee907b198aceef760a7d9428386b783 answers_sha256=de4e45fcf021237e6bbb846ea563abf49ab97e1a5b94b8bbdf258fdfb2dc66f1 unknown_commands=0
2026-12-03 16:14:59 UTC  DONE  all conditions hold
2026-12-03 16:30:35 UTC  DONE  all conditions hold
```
