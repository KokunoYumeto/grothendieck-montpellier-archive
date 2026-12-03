# How the run worked: Q157x4_57_157-4_285

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_57_157-4_285

Page: cote 157-4, scan 285. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:29 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=16
2026-12-03 15:53:10 UTC  CROP  P01 P01_c01.jpg scan_box=634,77,739,149 size=700x480
2026-12-03 15:53:11 UTC  CROP  P02 P02_c01.jpg scan_box=783,72,885,147 size=700x515
2026-12-03 15:53:11 UTC  CROP  P04 P04_c01.jpg scan_box=778,339,937,424 size=700x374
2026-12-03 15:53:11 UTC  CROP  P05 P05_c01.jpg scan_box=812,595,956,675 size=700x389
2026-12-03 15:53:11 UTC  CROP  P07 P07_c01.jpg scan_box=497,682,1079,856 size=700x209 on=G02
2026-12-03 15:53:12 UTC  CROP  P07 P07_c02.jpg scan_box=1050,640,1619,835 size=700x240 on=G02
2026-12-03 15:53:12 UTC  CROP  P08 P08_c01.jpg scan_box=290,977,682,1093 size=700x207
2026-12-03 15:53:12 UTC  CROP  P09 P09_c01.jpg scan_box=659,968,887,1071 size=700x316
2026-12-03 15:53:12 UTC  CROP  P11 P11_c01.jpg scan_box=570,1220,999,1310 size=700x147
2026-12-03 15:53:12 UTC  CROP  P13 P13_c01.jpg scan_box=534,1484,680,1578 size=700x451
2026-12-03 15:53:13 UTC  CROP  P14 P14_c01.jpg scan_box=577,1863,746,1947 size=700x348 on=G04
2026-12-03 15:53:13 UTC  CROP  P15 P15_c01.jpg scan_box=964,1881,1234,1963 size=700x213 on=G04
2026-12-03 15:53:13 UTC  CROP  P16 P16_c01.jpg scan_box=469,2017,651,2119 size=700x392
2026-12-03 15:54:32 UTC  CROP  P11 P11_c02.jpg scan_box=557,1255,693,1341 size=700x443
2026-12-03 15:54:58 UTC  READINGS  places=12 letters=12 seen_sha256=5d9edd889fc6401f24db20456b7139502596536664acb71ede33f2e394dce580
2026-12-03 15:57:29 UTC  CROP  X01 X01_c01.jpg scan_box=874,1046,1072,1129 size=700x293 on=G03
2026-12-03 15:57:29 UTC  CROP  X02 X02_c01.jpg scan_box=821,1762,1055,1843 size=700x242 on=G04
2026-12-03 15:57:29 UTC  CROP  X03 X03_c01.jpg scan_box=486,348,635,440 size=700x432 on=G02
2026-12-03 15:57:30 UTC  CROP  X04 X04_c01.jpg scan_box=722,1633,1001,1751 size=700x296 on=G03
2026-12-03 15:58:59 UTC  APPLY  places=12 changed=13 page_sha256=e031f8a1dcf4762a06c9f90bdeebb8e49a4a6f891780bfa34d5c525b613d22db answers_sha256=3809779b7354a796ad23677e94739b46538f18ada686b607564e02e8883a23f4 unknown_commands=0
2026-12-03 15:58:59 UTC  DONE  all conditions hold
```
