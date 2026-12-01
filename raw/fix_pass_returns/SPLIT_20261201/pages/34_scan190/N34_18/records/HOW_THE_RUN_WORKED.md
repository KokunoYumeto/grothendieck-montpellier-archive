# How the run worked: N34_18_34_190

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_18_34_190

Page: cote 34, scan 190. Written by tools/done.py from out/progress.log, 2026-12-01 18:02:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:42:02 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=24
2026-12-01 17:42:59 UTC  CROP  P06 P06_c01.jpg scan_box=883,316,1157,389 size=700x186
2026-12-01 17:43:00 UTC  CROP  P09 P09_c01.jpg scan_box=518,508,684,566 size=700x245
2026-12-01 17:43:01 UTC  CROP  P11 P11_c01.jpg scan_box=1184,432,1445,520 size=700x236
2026-12-01 17:43:01 UTC  CROP  P16 P16_c01.jpg scan_box=107,614,475,821 size=700x394
2026-12-01 17:43:02 UTC  CROP  P19 P19_c01.jpg scan_box=471,896,671,976 size=700x280
2026-12-01 17:43:02 UTC  CROP  P20 P20_c01.jpg scan_box=921,939,1047,1011 size=700x400
2026-12-01 17:43:03 UTC  CROP  P24 P24_c01.jpg scan_box=1259,1134,1455,1221 size=700x311
2026-12-01 17:43:03 UTC  CROP  P27 P27_c01.jpg scan_box=536,1395,784,1468 size=700x206
2026-12-01 17:43:04 UTC  CROP  P27 P27_c02.jpg scan_box=793,1370,1189,1456 size=700x152
2026-12-01 17:43:04 UTC  CROP  P31 P31_c01.jpg scan_box=162,1555,783,1660 size=700x118
2026-12-01 17:43:04 UTC  CROP  P32 P32_c01.jpg scan_box=846,1529,965,1601 size=700x424
2026-12-01 17:43:05 UTC  CROP  P33 P33_c01.jpg scan_box=1057,1525,1284,1583 size=700x179
2026-12-01 17:43:05 UTC  CROP  P37 P37_c01.jpg scan_box=321,1616,538,1696 size=700x258
2026-12-01 17:43:06 UTC  CROP  P51 P51_c01.jpg scan_box=1610,2066,1662,2138 size=506x700
2026-12-01 17:43:06 UTC  CROP  P53 P53_c01.jpg scan_box=11,1030,183,1255 size=535x700
2026-12-01 17:43:06 UTC  CROP  P55 P55_c01.jpg scan_box=0,1410,152,2084 size=158x700
2026-12-01 17:43:53 UTC  CROP  P53 P53_c02.jpg scan_box=1366,11,1664,106 size=700x223
2026-12-01 17:44:08 UTC  CROP  P16 P16_c02.jpg scan_box=463,715,842,831 size=700x214
2026-12-01 17:44:42 UTC  READINGS  places=15 letters=30 seen_sha256=7fe5a590b4fa966b881b97cd64dc269fa194cd1725fd6aa61bff19906ab60f0b
2026-12-01 17:45:38 UTC  CROP  P53 P53_c03.jpg scan_box=19,1863,88,1985 size=396x700
2026-12-01 17:47:09 UTC  APPLY  places=15 changed=8 page_sha256=2d11915827e44f637f9b69690b7cba484add066c779539bb2b192d9ea497839e answers_sha256=1a29934d72d19fe87515a65759ae7ae441fd5690f8abea7a6ef633c1c939a0bf unknown_commands=0
2026-12-01 17:47:09 UTC  DONE  all conditions hold
2026-12-01 18:02:38 UTC  DONE  all conditions hold
```
