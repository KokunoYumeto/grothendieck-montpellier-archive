# How the run worked: Q157x5_13_157-5_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_13_157-5_066

Page: cote 157-5, scan 66. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:36 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=22
2026-12-03 15:43:21 UTC  CROP  P02 P02_c01.jpg scan_box=771,99,892,182 size=700x480
2026-12-03 15:43:22 UTC  CROP  P06 P06_c01.jpg scan_box=542,552,783,722 size=700x494
2026-12-03 15:43:22 UTC  CROP  P06 P06_c02.jpg scan_box=827,557,968,751 size=509x700
2026-12-03 15:43:22 UTC  CROP  P06 P06_c03.jpg scan_box=636,852,764,940 size=700x481
2026-12-03 15:43:22 UTC  CROP  P07 P07_c01.jpg scan_box=699,1066,809,1146 size=700x509
2026-12-03 15:43:23 UTC  CROP  P10 P10_c01.jpg scan_box=1270,1193,1390,1265 size=700x420
2026-12-03 15:43:23 UTC  CROP  P12 P12_c01.jpg scan_box=1063,1285,1191,1376 size=700x498
2026-12-03 15:43:23 UTC  CROP  P16 P16_c01.jpg scan_box=1136,1460,1524,1553 size=700x168
2026-12-03 15:43:23 UTC  CROP  P17 P17_c01.jpg scan_box=278,1606,652,1765 size=700x298
2026-12-03 15:43:24 UTC  CROP  P19 P19_c01.jpg scan_box=1276,1762,1486,1878 size=700x387
2026-12-03 15:43:24 UTC  CROP  P22 P22_c01.jpg scan_box=1104,2162,1262,2254 size=700x408
2026-12-03 15:43:24 UTC  CROP  X01 X01_c01.jpg scan_box=570,281,755,359 size=700x295 on=G01
2026-12-03 15:43:24 UTC  CROP  X02 X02_c01.jpg scan_box=544,1287,656,1379 size=700x575 on=G03
2026-12-03 15:44:17 UTC  READINGS  places=9 letters=9 seen_sha256=6c6406114615ca2223be925fd4889d171602a205be0a1d956f7f66ecf1053821
2026-12-03 15:45:38 UTC  CROP  X03 X03_c01.jpg scan_box=993,366,1137,432 size=700x321 on=G01
2026-12-03 15:46:29 UTC  APPLY  places=9 changed=11 page_sha256=e7f2ae68890435c25a9be3ce429a909883a541b06c0da1a151bc442ede6fb796 answers_sha256=a0eba192c18323cb5fc9b307b8131181a227257ab325934f5233365de075b5f2 unknown_commands=0
2026-12-03 15:46:29 UTC  DONE  all conditions hold
2026-12-03 16:06:29 UTC  DONE  all conditions hold
```
