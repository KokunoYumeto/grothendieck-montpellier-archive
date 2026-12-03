# How the run worked: Q157x5_72_157-5_363

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_72_157-5_363

Page: cote 157-5, scan 363. Written by tools/done.py from out/progress.log, 2026-12-03 18:36:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:23:43 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=22
2026-12-03 18:24:33 UTC  CROP  P01 P01_c01.jpg scan_box=743,11,879,112 size=700x520 on=page
2026-12-03 18:24:33 UTC  CROP  P02 P02_c01.jpg scan_box=476,140,625,197 size=700x268
2026-12-03 18:24:33 UTC  CROP  P05 P05_c01.jpg scan_box=1396,307,1541,376 size=700x333
2026-12-03 18:24:33 UTC  CROP  P07 P07_c01.jpg scan_box=1064,585,1277,696 size=700x365
2026-12-03 18:24:34 UTC  CROP  P07 P07_c02.jpg scan_box=1275,582,1527,685 size=700x286
2026-12-03 18:24:34 UTC  CROP  P10 P10_c01.jpg scan_box=1330,1073,1605,1138 size=700x165
2026-12-03 18:24:34 UTC  CROP  P12 P12_c01.jpg scan_box=901,1182,1009,1284 size=700x661
2026-12-03 18:24:34 UTC  CROP  P14 P14_c01.jpg scan_box=281,1469,635,1600 size=700x259
2026-12-03 18:24:34 UTC  CROP  P15 P15_c01.jpg scan_box=881,1546,994,1659 size=700x700
2026-12-03 18:24:34 UTC  CROP  P15 P15_c02.jpg scan_box=1101,1543,1191,1639 size=656x700
2026-12-03 18:24:35 UTC  CROP  P15 P15_c03.jpg scan_box=1308,1464,1621,1592 size=700x286
2026-12-03 18:24:35 UTC  CROP  P16 P16_c01.jpg scan_box=939,1750,1063,1829 size=700x446
2026-12-03 18:24:35 UTC  CROP  P18 P18_c01.jpg scan_box=997,1953,1285,2099 size=700x355
2026-12-03 18:24:35 UTC  CROP  P21 P21_c01.jpg scan_box=1105,2143,1274,2235 size=700x381
2026-12-03 18:26:37 UTC  READINGS  places=11 letters=11 seen_sha256=001ef2684569042ffc4c4a2760c626d97eadfa8ca3ea3729d54ddf408d60701f
2026-12-03 18:28:40 UTC  CROP  X01 X01_c01.jpg scan_box=1528,1690,1672,1777 size=700x423 on=G04
2026-12-03 18:30:53 UTC  APPLY  places=11 changed=7 page_sha256=f6d941d335e5e172729e3f96894d89109a38c6a04a707f7ad42024d4bee50aea answers_sha256=5a8f510474f2ccc2ed279ce488eafce74f638b9b709930a4de5a398537144c5c unknown_commands=0
2026-12-03 18:30:53 UTC  DONE  all conditions hold
2026-12-03 18:36:58 UTC  DONE  all conditions hold
```
