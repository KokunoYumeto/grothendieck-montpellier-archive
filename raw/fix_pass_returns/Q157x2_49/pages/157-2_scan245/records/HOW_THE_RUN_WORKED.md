# How the run worked: Q157x2_49_157-2_245

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_49_157-2_245

Page: cote 157-2, scan 245. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:48 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=19
2026-12-03 15:27:52 UTC  CROP  P02 P02_c01.jpg scan_box=1047,77,1103,141 size=612x700
2026-12-03 15:27:53 UTC  CROP  P03 P03_c01.jpg scan_box=322,251,471,329 size=700x366
2026-12-03 15:27:53 UTC  CROP  P04 P04_c01.jpg scan_box=544,217,819,336 size=700x303
2026-12-03 15:27:53 UTC  CROP  P06 P06_c01.jpg scan_box=1198,287,1367,367 size=700x331
2026-12-03 15:27:54 UTC  CROP  P07 P07_c01.jpg scan_box=624,399,715,460 size=700x469
2026-12-03 15:27:54 UTC  CROP  P09 P09_c01.jpg scan_box=299,453,736,567 size=700x183
2026-12-03 15:27:54 UTC  CROP  P11 P11_c01.jpg scan_box=704,548,794,629 size=700x630
2026-12-03 15:27:55 UTC  CROP  P13 P13_c01.jpg scan_box=709,1024,943,1141 size=700x350
2026-12-03 15:27:55 UTC  CROP  P13 P13_c02.jpg scan_box=755,1142,950,1241 size=700x355
2026-12-03 15:27:55 UTC  CROP  P15 P15_c01.jpg scan_box=838,1323,1324,1396 size=700x105
2026-12-03 15:27:55 UTC  CROP  P17 P17_c01.jpg scan_box=869,1917,982,1996 size=700x489
2026-12-03 15:27:56 UTC  CROP  P18 P18_c01.jpg scan_box=661,2089,774,2161 size=700x446
2026-12-03 15:27:56 UTC  CROP  P21 P21_c01.jpg scan_box=23,306,295,585 size=682x700 on=G01
2026-12-03 15:29:22 UTC  READINGS  places=12 letters=12 seen_sha256=dcae583f8b386428897eb6c2572e0a45e98ebbb89c790139ef25b1ed5740a106
2026-12-03 15:30:48 UTC  CROP  P04 P04_c02.jpg scan_box=551,224,642,270 size=700x354
2026-12-03 15:30:48 UTC  CROP  X01 X01_c01.jpg scan_box=839,462,950,587 size=622x700 on=G01
2026-12-03 15:32:36 UTC  APPLY  places=12 changed=8 page_sha256=1b20f94be2a8a4b508534652f02c02b0a360edff98284e21ea6d11aa5dc10d53 answers_sha256=308d5e12c534aa24c8d481035f528010117d5358703c0b8161ec1be916a61dc8 unknown_commands=0
2026-12-03 15:32:36 UTC  DONE  all conditions hold
```
