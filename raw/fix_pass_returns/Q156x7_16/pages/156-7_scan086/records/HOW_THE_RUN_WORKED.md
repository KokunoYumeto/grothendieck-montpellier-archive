# How the run worked: Q156x7_16_156-7_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_16_156-7_086

Page: cote 156-7, scan 86. Written by tools/done.py from out/progress.log, 2026-12-03 15:04:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:56:55 UTC  PLACES  places=20 pictures=5 his=1 placed_by_map=21
2026-12-03 14:58:15 UTC  CROP  P01 P01_c01.jpg scan_box=857,206,1012,296 size=700x406
2026-12-03 14:58:15 UTC  CROP  P03 P03_c01.jpg scan_box=672,436,774,522 size=700x590
2026-12-03 14:58:15 UTC  CROP  P04 P04_c01.jpg scan_box=609,551,773,630 size=700x337
2026-12-03 14:58:15 UTC  CROP  P05 P05_c01.jpg scan_box=897,618,1496,725 size=700x125
2026-12-03 14:58:15 UTC  CROP  P06 P06_c01.jpg scan_box=1126,702,1393,789 size=700x228
2026-12-03 14:58:16 UTC  CROP  P07 P07_c01.jpg scan_box=269,809,659,950 size=700x253
2026-12-03 14:58:16 UTC  CROP  P08 P08_c01.jpg scan_box=260,1015,471,1127 size=700x372
2026-12-03 14:58:16 UTC  CROP  P09 P09_c01.jpg scan_box=1169,984,1556,1073 size=700x161
2026-12-03 14:58:16 UTC  CROP  P10 P10_c01.jpg scan_box=1215,1064,1583,1182 size=700x224
2026-12-03 14:58:16 UTC  CROP  P11 P11_c01.jpg scan_box=611,1279,1016,1389 size=700x190
2026-12-03 14:58:17 UTC  CROP  P12 P12_c01.jpg scan_box=249,1430,402,1530 size=700x458
2026-12-03 14:58:17 UTC  CROP  P13 P13_c01.jpg scan_box=568,1442,1070,1553 size=700x155
2026-12-03 14:58:32 UTC  CROP  P14 P14_c01.jpg scan_box=1086,1535,1195,1618 size=700x533
2026-12-03 14:58:32 UTC  CROP  P15 P15_c01.jpg scan_box=496,1639,776,1743 size=700x260
2026-12-03 14:58:32 UTC  CROP  P16 P16_c01.jpg scan_box=666,1784,930,1863 size=700x209
2026-12-03 14:58:33 UTC  CROP  P16 P16_c02.jpg scan_box=284,1799,383,1893 size=700x665
2026-12-03 14:58:33 UTC  CROP  P17 P17_c01.jpg scan_box=1136,1833,1624,1981 size=700x212
2026-12-03 14:58:33 UTC  CROP  P18 P18_c01.jpg scan_box=990,1963,1228,2047 size=700x247
2026-12-03 14:58:33 UTC  CROP  P19 P19_c01.jpg scan_box=820,2116,1271,2202 size=700x133
2026-12-03 14:58:33 UTC  CROP  P19 P19_c02.jpg scan_box=1248,2107,1436,2194 size=700x324
2026-12-03 14:58:34 UTC  CROP  P20 P20_c01.jpg scan_box=566,2193,1060,2277 size=700x119
2026-12-03 14:58:34 UTC  CROP  P21 P21_c01.jpg scan_box=671,2272,856,2335 size=700x238
2026-12-03 14:59:47 UTC  CROP  P01 P01_c02.jpg scan_box=388,122,618,198 size=700x231
2026-12-03 14:59:48 UTC  CROP  P09 P09_c02.jpg scan_box=1487,995,1560,1058 size=700x604
2026-12-03 14:59:48 UTC  CROP  P16 P16_c03.jpg scan_box=1072,1781,1189,1857 size=700x455
2026-12-03 15:00:49 UTC  READINGS  places=20 letters=40 seen_sha256=29695c6c46ed50deab5f6af25c3eea9e903fd83c70527303910cfcdbc1a0b182
2026-12-03 15:02:02 UTC  CROP  X01 X01_c01.jpg scan_box=387,121,616,196 size=700x229 on=G01
2026-12-03 15:02:02 UTC  CROP  P18 P18_c02.jpg scan_box=1461,1963,1612,2045 size=700x380
2026-12-03 15:02:02 UTC  CROP  P20 P20_c02.jpg scan_box=1067,2190,1157,2271 size=700x630
2026-12-03 15:04:27 UTC  APPLY  places=20 changed=9 page_sha256=6e039a14a0cc03c3671b471e86f52d1b76e1d45d3e9404317aa772725cc3d724 answers_sha256=92e23e5d04a1c5d7ebbd6498fc953dbb9c3520c3a6d3e1192913d990b187ba6c unknown_commands=0
2026-12-03 15:04:27 UTC  DONE  all conditions hold
```
