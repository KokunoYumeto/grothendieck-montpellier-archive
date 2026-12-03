# How the run worked: Q29_19_29_135

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_19_29_135

Page: cote 29, scan 135. Written by tools/done.py from out/progress.log, 2026-12-03 15:19:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:10:24 UTC  PLACES  places=16 pictures=4 his=5 placed_by_map=20
2026-12-03 15:12:07 UTC  CROP  P02 P02_c01.jpg scan_box=799,148,1095,230 size=700x194
2026-12-03 15:12:08 UTC  CROP  P03 P03_c01.jpg scan_box=1134,136,1441,237 size=700x230
2026-12-03 15:12:09 UTC  CROP  P04 P04_c01.jpg scan_box=931,210,1024,318 size=603x700
2026-12-03 15:12:09 UTC  CROP  P05 P05_c01.jpg scan_box=1325,235,1587,324 size=700x238
2026-12-03 15:12:10 UTC  CROP  P09 P09_c01.jpg scan_box=856,437,1309,546 size=700x168
2026-12-03 15:12:10 UTC  CROP  P10 P10_c01.jpg scan_box=720,542,969,624 size=700x231
2026-12-03 15:12:11 UTC  CROP  P11 P11_c01.jpg scan_box=207,527,597,714 size=700x336
2026-12-03 15:12:12 UTC  CROP  P12 P12_c01.jpg scan_box=1071,611,1672,712 size=700x118
2026-12-03 15:12:12 UTC  CROP  P14 P14_c01.jpg scan_box=11,953,256,1524 size=300x700 on=page.jpg
2026-12-03 15:12:13 UTC  CROP  P14 P14_c02.jpg scan_box=15,452,256,992 size=312x700 on=page.jpg
2026-12-03 15:12:14 UTC  CROP  P14 P14_c03.jpg scan_box=19,0,260,547 size=308x700 on=page.jpg
2026-12-03 15:12:14 UTC  CROP  P15 P15_c01.jpg scan_box=7,1559,185,2134 size=217x700 on=page.jpg
2026-12-03 15:12:15 UTC  CROP  P16 P16_c01.jpg scan_box=377,826,743,936 size=700x210
2026-12-03 15:12:16 UTC  CROP  P17 P17_c01.jpg scan_box=1042,831,1173,942 size=700x593
2026-12-03 15:12:16 UTC  CROP  P18 P18_c01.jpg scan_box=707,972,1244,1060 size=700x115
2026-12-03 15:12:17 UTC  CROP  P19 P19_c01.jpg scan_box=1242,1569,1653,1675 size=700x181
2026-12-03 15:12:17 UTC  CROP  P19 P19_c02.jpg scan_box=337,1662,1134,1754 size=700x81
2026-12-03 15:12:18 UTC  CROP  P20 P20_c01.jpg scan_box=966,1731,1329,1815 size=700x162
2026-12-03 15:12:19 UTC  CROP  P21 P21_c01.jpg scan_box=3,1098,248,1528 size=399x700 on=page.jpg
2026-12-03 15:13:56 UTC  READINGS  places=16 letters=32 seen_sha256=662e09d006e0d6d0f5b82398c7a6cd7589569ea429265d44dd109308a6e34450
2026-12-03 15:16:09 UTC  CROP  P14 P14_c04.jpg scan_box=39,208,118,650 size=125x700 on=page.jpg
2026-12-03 15:16:09 UTC  CROP  X02 X02_c01.jpg scan_box=933,1386,1583,1497 size=700x120 on=page.jpg
2026-12-03 15:16:10 UTC  CROP  X01 X01_c01.jpg scan_box=712,624,1197,710 size=700x124 on=G02
2026-12-03 15:19:03 UTC  APPLY  places=16 changed=11 page_sha256=41bcc26fb815575aa35f8e4726349863642e75c409a16259eda139aa1fb02008 answers_sha256=f76fe24a04fd713de70b00b6631fdc3af8328fed06c957078211304b9648cbe7 unknown_commands=0
2026-12-03 15:19:03 UTC  DONE  all conditions hold
2026-12-03 15:19:29 UTC  DONE  all conditions hold
```
