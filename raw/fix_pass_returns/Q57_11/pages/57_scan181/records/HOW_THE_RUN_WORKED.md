# How the run worked: Q57_11_57_181

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_11_57_181

Page: cote 57, scan 181. Written by tools/done.py from out/progress.log, 2026-12-03 14:35:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:28:42 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=24
2026-12-03 14:30:07 UTC  CROP  P01 P01_c01.jpg scan_box=992,78,1077,130 size=700x428
2026-12-03 14:30:07 UTC  CROP  P02 P02_c01.jpg scan_box=1190,161,1411,232 size=700x225
2026-12-03 14:30:07 UTC  CROP  P04 P04_c01.jpg scan_box=1353,316,1418,384 size=669x700
2026-12-03 14:30:07 UTC  CROP  P04 P04_c02.jpg scan_box=1209,1426,1263,1474 size=700x622 on=G03
2026-12-03 14:30:08 UTC  CROP  P05 P05_c01.jpg scan_box=649,590,914,659 size=700x182
2026-12-03 14:30:08 UTC  CROP  P07 P07_c01.jpg scan_box=1428,667,1749,773 size=700x231
2026-12-03 14:30:08 UTC  CROP  P11 P11_c01.jpg scan_box=84,1285,308,1528 size=645x700
2026-12-03 14:30:08 UTC  CROP  P14 P14_c01.jpg scan_box=1382,1525,1590,1602 size=700x259
2026-12-03 14:30:08 UTC  CROP  P16 P16_c01.jpg scan_box=931,1685,1111,1763 size=700x303
2026-12-03 14:30:08 UTC  CROP  P17 P17_c01.jpg scan_box=521,1836,659,1897 size=700x309 on=G05
2026-12-03 14:30:08 UTC  CROP  P20 P20_c01.jpg scan_box=517,2077,609,2120 size=700x327
2026-12-03 14:30:09 UTC  CROP  P22 P22_c01.jpg scan_box=1203,2009,1465,2065 size=700x150
2026-12-03 14:30:09 UTC  CROP  P23 P23_c01.jpg scan_box=520,2173,642,2206 size=700x189
2026-12-03 14:30:09 UTC  CROP  P24 P24_c01.jpg scan_box=1246,2156,1360,2209 size=700x325
2026-12-03 14:30:09 UTC  CROP  X01 X01_c01.jpg scan_box=920,1518,1124,1604 size=700x295 on=G04
2026-12-03 14:31:05 UTC  CROP  P11 P11_c02.jpg scan_box=155,1285,234,1365 size=691x700
2026-12-03 14:31:38 UTC  READINGS  places=13 letters=24 seen_sha256=b64131b573c8311d61775c3f80d758c70f0d38acf946dc6dad7170e3914bea16
2026-12-03 14:32:55 UTC  CROP  X02 X02_c01.jpg scan_box=523,313,603,379 size=700x578 on=G01
2026-12-03 14:32:55 UTC  CROP  X03 X03_c01.jpg scan_box=1029,405,1159,475 size=700x377 on=G01
2026-12-03 14:34:01 UTC  CROP  X04 X04_c01.jpg scan_box=618,680,810,748 size=700x248 on=G02
2026-12-03 14:35:12 UTC  APPLY  places=13 changed=7 page_sha256=d7ec8893755b0a83d5a32e4fdea91fa4c38d6bab46617dbc9c046487dea13ad8 answers_sha256=9b3266d57637e4aeeedbcd9ab348a8b06b2fd9e3980420fa7c6af8ab51ea9af4 unknown_commands=0
2026-12-03 14:35:12 UTC  DONE  all conditions hold
```
