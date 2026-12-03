# How the run worked: Q157x1_52_157-1_263

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_52_157-1_263

Page: cote 157-1, scan 263. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:34 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=18
2026-12-03 15:53:56 UTC  CROP  P01 P01_c01.jpg scan_box=501,297,585,406 size=539x700
2026-12-03 15:53:56 UTC  CROP  P02 P02_c01.jpg scan_box=935,309,1013,380 size=700x637
2026-12-03 15:53:56 UTC  CROP  P03 P03_c01.jpg scan_box=1509,379,1665,450 size=700x319
2026-12-03 15:53:57 UTC  CROP  P04 P04_c01.jpg scan_box=850,501,1101,612 size=700x310
2026-12-03 15:53:57 UTC  CROP  P05 P05_c01.jpg scan_box=1021,720,1110,818 size=636x700
2026-12-03 15:53:57 UTC  CROP  P06 P06_c01.jpg scan_box=1360,698,1529,798 size=700x414
2026-12-03 15:53:57 UTC  CROP  P07 P07_c01.jpg scan_box=711,954,991,1262 size=636x700 on=page.jpg
2026-12-03 15:53:57 UTC  CROP  P09 P09_c01.jpg scan_box=263,1525,597,1633 size=700x226
2026-12-03 15:53:58 UTC  CROP  P10 P10_c01.jpg scan_box=602,1719,745,1815 size=700x470
2026-12-03 15:53:58 UTC  CROP  P11 P11_c01.jpg scan_box=680,1911,858,2032 size=700x476
2026-12-03 15:53:58 UTC  CROP  P13 P13_c01.jpg scan_box=562,2026,890,2127 size=700x216
2026-12-03 15:53:58 UTC  CROP  P13 P13_c02.jpg scan_box=935,2034,1037,2099 size=700x446
2026-12-03 15:53:58 UTC  CROP  P14 P14_c01.jpg scan_box=390,2111,1017,2212 size=700x113
2026-12-03 15:53:59 UTC  CROP  P16 P16_c01.jpg scan_box=529,2105,820,2164 size=700x142
2026-12-03 15:55:04 UTC  READINGS  places=12 letters=12 seen_sha256=c8c9d3f3bf4be5e5a8e3c577a07d805208dd70e2488dd33ca4ed6311a983d5eb
2026-12-03 15:56:16 UTC  CROP  P16 P16_c02.jpg scan_box=666,2104,802,2155 size=700x262
2026-12-03 15:58:10 UTC  CROP  X01 X01_c01.jpg scan_box=269,2099,673,2215 size=700x201 on=G03
2026-12-03 15:59:03 UTC  APPLY  places=12 changed=9 page_sha256=b28a42dca54d6ccae547ab83c37d61b65fbe7829df7a694c4e1f039675158b5a answers_sha256=0e219201ae1caabe0d7b3084c02e9b01177fb4ca2af26e0e528b1ffdb14e358d unknown_commands=0
2026-12-03 15:59:03 UTC  DONE  all conditions hold
```
