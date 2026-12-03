# How the run worked: Q157x4_39_157-4_197

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_39_157-4_197

Page: cote 157-4, scan 197. Written by tools/done.py from out/progress.log, 2026-12-03 17:43:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:28:35 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=22
2026-12-03 17:29:32 UTC  CROP  P01 P01_c01.jpg scan_box=461,130,1014,326 size=700x248
2026-12-03 17:29:33 UTC  CROP  P08 P08_c01.jpg scan_box=600,1313,825,1385 size=700x224
2026-12-03 17:29:33 UTC  CROP  P09 P09_c01.jpg scan_box=848,1279,926,1355 size=700x682
2026-12-03 17:29:33 UTC  CROP  P10 P10_c01.jpg scan_box=1120,1138,1658,1296 size=700x206
2026-12-03 17:29:33 UTC  CROP  P10 P10_c02.jpg scan_box=692,1259,1455,1433 size=700x160
2026-12-03 17:29:34 UTC  CROP  P11 P11_c01.jpg scan_box=1332,1480,1511,1590 size=700x430
2026-12-03 17:29:34 UTC  CROP  P17 P17_c01.jpg scan_box=479,2090,688,2167 size=700x258 on=G03
2026-12-03 17:29:34 UTC  CROP  P19 P19_c01.jpg scan_box=265,2259,349,2353 size=626x700
2026-12-03 17:29:34 UTC  CROP  P20 P20_c01.jpg scan_box=587,2252,698,2326 size=700x467
2026-12-03 17:30:49 UTC  CROP  P10 P10_c03.jpg scan_box=714,1317,1123,1439 size=700x209
2026-12-03 17:31:51 UTC  READINGS  places=8 letters=8 seen_sha256=4fe9bf9bd239e371399b1e7d16b4c9aa83fbba67098dd83910cdef9fb1733a41
2026-12-03 17:32:43 UTC  CROP  X01 X01_c01.jpg scan_box=980,814,1103,889 size=700x427 on=G02
2026-12-03 17:32:44 UTC  CROP  X02 X02_c01.jpg scan_box=1199,1572,1510,1680 size=700x243 on=G03
2026-12-03 17:34:13 UTC  APPLY  places=8 changed=9 page_sha256=074d2f81df6624eed4549fe1ebdde985766525db7d23f4fd66c4a8f771dd6a0a answers_sha256=026e554b08dec3ebc9d38a9825d5a44fa79638666847b68abfb4c7f34b35b5fd unknown_commands=0
2026-12-03 17:34:13 UTC  DONE  all conditions hold
2026-12-03 17:43:06 UTC  DONE  all conditions hold
```
