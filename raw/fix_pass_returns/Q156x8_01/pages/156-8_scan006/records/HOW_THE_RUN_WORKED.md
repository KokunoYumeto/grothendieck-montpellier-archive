# How the run worked: Q156x8_01_156-8_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_01_156-8_006

Page: cote 156-8, scan 6. Written by tools/done.py from out/progress.log, 2026-12-03 12:11:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:06:11 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=17
2026-12-03 12:06:59 UTC  CROP  P01 P01_c01.jpg scan_box=494,19,773,92 size=700x183
2026-12-03 12:06:59 UTC  CROP  P02 P02_c01.jpg scan_box=959,17,1205,82 size=700x185
2026-12-03 12:06:59 UTC  CROP  P02 P02_c02.jpg scan_box=1224,16,1547,83 size=700x145
2026-12-03 12:07:00 UTC  CROP  P03 P03_c01.jpg scan_box=423,85,622,162 size=700x271
2026-12-03 12:07:00 UTC  CROP  P04 P04_c01.jpg scan_box=1358,61,1562,137 size=700x261
2026-12-03 12:07:00 UTC  CROP  P05 P05_c01.jpg scan_box=298,156,558,234 size=700x210
2026-12-03 12:07:00 UTC  CROP  P06 P06_c01.jpg scan_box=616,203,840,353 size=700x469
2026-12-03 12:07:00 UTC  CROP  P07 P07_c01.jpg scan_box=280,451,448,528 size=700x321
2026-12-03 12:07:00 UTC  CROP  P08 P08_c01.jpg scan_box=581,449,786,533 size=700x287
2026-12-03 12:07:00 UTC  CROP  P09 P09_c01.jpg scan_box=995,514,1604,609 size=700x109
2026-12-03 12:07:01 UTC  CROP  P10 P10_c01.jpg scan_box=728,631,1039,709 size=700x176
2026-12-03 12:07:01 UTC  CROP  P11 P11_c01.jpg scan_box=1259,601,1364,704 size=700x687
2026-12-03 12:07:01 UTC  CROP  P12 P12_c01.jpg scan_box=292,737,456,839 size=700x435
2026-12-03 12:07:01 UTC  CROP  P14 P14_c01.jpg scan_box=556,954,1118,1082 size=700x159
2026-12-03 12:07:01 UTC  CROP  P15 P15_c01.jpg scan_box=493,1059,894,1195 size=700x237
2026-12-03 12:07:01 UTC  CROP  P16 P16_c01.jpg scan_box=1018,1110,1465,1217 size=700x168
2026-12-03 12:07:02 UTC  CROP  P17 P17_c01.jpg scan_box=1114,1198,1385,1283 size=700x220
2026-12-03 12:07:54 UTC  READINGS  places=16 letters=32 seen_sha256=c5b0b0a963a69785f62ad8896a7ae6a93f908c8b151d6e85bff1ca97b271b7a1
2026-12-03 12:08:31 UTC  CROP  P06 P06_c02.jpg scan_box=879,254,1556,342 size=700x91
2026-12-03 12:08:31 UTC  CROP  X01 X01_c01.jpg scan_box=1136,359,1239,434 size=700x510 on=G01
2026-12-03 12:08:31 UTC  CROP  X02 X02_c01.jpg scan_box=1320,115,1653,188 size=700x153 on=G01
2026-12-03 12:11:24 UTC  APPLY  places=16 changed=8 page_sha256=809fbe3811541757eb248a33e639d0edc64f7d362c8e8ca12cf6375ac1b7ddd1 answers_sha256=1bfe0609c5c8b43733fbe889bac078a3e6f236e32ff4981a0effff0f32f35835 unknown_commands=0
2026-12-03 12:11:24 UTC  DONE  all conditions hold
```
