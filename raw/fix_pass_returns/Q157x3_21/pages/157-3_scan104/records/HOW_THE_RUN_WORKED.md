# How the run worked: Q157x3_21_157-3_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_21_157-3_104

Page: cote 157-3, scan 104. Written by tools/done.py from out/progress.log, 2026-12-03 17:17:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:11:02 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=22
2026-12-03 17:12:04 UTC  CROP  P01 P01_c01.jpg scan_box=1240,292,1573,353 size=700x128
2026-12-03 17:12:04 UTC  CROP  P05 P05_c01.jpg scan_box=1243,846,1417,947 size=700x406
2026-12-03 17:12:04 UTC  CROP  P09 P09_c01.jpg scan_box=1110,993,1253,1065 size=700x352
2026-12-03 17:12:04 UTC  CROP  P12 P12_c01.jpg scan_box=551,1365,858,1457 size=700x210
2026-12-03 17:12:04 UTC  CROP  P14 P14_c01.jpg scan_box=1270,1383,1540,1463 size=700x207
2026-12-03 17:12:05 UTC  CROP  P23 P23_c01.jpg scan_box=19,103,259,541 size=384x700 on=page.jpg
2026-12-03 17:12:05 UTC  CROP  X01 X01_c01.jpg scan_box=1209,1119,1372,1278 size=700x683 on=G03
2026-12-03 17:13:21 UTC  CROP  P06 P06_c01.jpg scan_box=524,974,639,1064 size=700x548
2026-12-03 17:14:07 UTC  READINGS  places=6 letters=6 seen_sha256=7f3d9a066784f8394762446f87163609786b3074e9a69444b4d6761f7105b704
2026-12-03 17:16:08 UTC  CROP  X02 X02_c01.jpg scan_box=1251,561,1425,640 size=700x318 on=G02
2026-12-03 17:17:03 UTC  APPLY  places=6 changed=5 page_sha256=3df9a3471f7ee28eddea72c902daa2f303609bf45c3d96aa0e5114e197d00bb1 answers_sha256=32546f78915c0cee4e28e5168c2e38a445bffb5068a75a4612938e3d0d816d32 unknown_commands=0
2026-12-03 17:17:04 UTC  DONE  all conditions hold
```
