# How the run worked: Q138_11_138_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_11_138_071

Page: cote 138, scan 71. Written by tools/done.py from out/progress.log, 2026-12-03 08:53:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:45:04 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=18
2026-12-03 08:45:40 UTC  CROP  P02 P02_c01.jpg scan_box=989,457,1135,542 size=700x408
2026-12-03 08:45:41 UTC  CROP  P06 P06_c01.jpg scan_box=1084,930,1561,1030 size=700x147
2026-12-03 08:45:41 UTC  CROP  P07 P07_c01.jpg scan_box=832,1131,949,1193 size=700x371
2026-12-03 08:45:42 UTC  CROP  P16 P16_c01.jpg scan_box=1367,1940,1679,2047 size=700x240
2026-12-03 08:45:42 UTC  CROP  P17 P17_c01.jpg scan_box=1267,2072,1415,2166 size=700x445
2026-12-03 08:45:42 UTC  CROP  P18 P18_c01.jpg scan_box=639,2214,885,2320 size=700x302
2026-12-03 08:47:14 UTC  CROP  X01 X01_c01.jpg scan_box=657,1479,1220,1592 size=700x140 on=G03
2026-12-03 08:47:15 UTC  CROP  P17 P17_c02.jpg scan_box=218,1984,378,2109 size=700x547 on=G04
2026-12-03 08:48:00 UTC  CROP  X01 X01_c02.jpg scan_box=1152,1481,1568,1703 size=700x374 on=G03
2026-12-03 08:48:26 UTC  READINGS  places=7 letters=14 seen_sha256=9c23086cb4c402c4db657bc1ea3fada96265f8f2bd6f1ca05be1a57934dfd870
2026-12-03 08:50:49 UTC  CROP  X02 X02_c01.jpg scan_box=824,566,1035,665 size=700x328 on=G01
2026-12-03 08:52:18 UTC  APPLY  places=7 changed=7 page_sha256=d2aa83c973c326b4f8e873573486e1a2c0adf2312801c41d7bf0376bfb932671 answers_sha256=99cdfcd1faf5850b13ae9c6822e4eca3253245948fc8df796a0426ef2d442230 unknown_commands=0
2026-12-03 08:52:18 UTC  DONE  all conditions hold
2026-12-03 08:53:10 UTC  DONE  all conditions hold
```
