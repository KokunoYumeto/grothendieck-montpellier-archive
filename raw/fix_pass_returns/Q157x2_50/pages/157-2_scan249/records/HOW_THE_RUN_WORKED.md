# How the run worked: Q157x2_50_157-2_249

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_50_157-2_249

Page: cote 157-2, scan 249. Written by tools/done.py from out/progress.log, 2026-12-03 15:40:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:04 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=16
2026-12-03 15:35:58 UTC  CROP  P01 P01_c01.jpg scan_box=708,36,793,97 size=700x502
2026-12-03 15:35:59 UTC  CROP  P02 P02_c01.jpg scan_box=1099,75,1224,143 size=700x381
2026-12-03 15:35:59 UTC  CROP  P03 P03_c01.jpg scan_box=545,279,657,364 size=700x531
2026-12-03 15:36:00 UTC  CROP  P03 P03_c02.jpg scan_box=1197,276,1269,343 size=700x651
2026-12-03 15:36:00 UTC  CROP  P04 P04_c01.jpg scan_box=991,536,1091,606 size=700x490
2026-12-03 15:36:00 UTC  CROP  P04 P04_c02.jpg scan_box=1232,465,1539,628 size=700x372
2026-12-03 15:36:01 UTC  CROP  P05 P05_c01.jpg scan_box=653,699,787,805 size=700x554
2026-12-03 15:36:01 UTC  CROP  P05 P05_c02.jpg scan_box=834,696,976,773 size=700x380
2026-12-03 15:36:02 UTC  CROP  P07 P07_c01.jpg scan_box=1257,983,1374,1053 size=700x419
2026-12-03 15:36:02 UTC  CROP  P10 P10_c01.jpg scan_box=867,1416,1064,1518 size=700x362
2026-12-03 15:36:03 UTC  CROP  P10 P10_c02.jpg scan_box=1302,1496,1608,1604 size=700x247
2026-12-03 15:36:03 UTC  CROP  P11 P11_c01.jpg scan_box=844,1612,991,1710 size=700x467
2026-12-03 15:36:04 UTC  CROP  P12 P12_c01.jpg scan_box=763,1680,1039,1765 size=700x216
2026-12-03 15:37:27 UTC  CROP  X01 X01_c01.jpg scan_box=602,187,695,242 size=700x414 on=G01
2026-12-03 15:37:28 UTC  CROP  X02 X02_c01.jpg scan_box=182,1233,290,1325 size=700x596 on=G04
2026-12-03 15:37:28 UTC  READINGS  places=9 letters=9 seen_sha256=998a5cbca866743586c9b2c692840676b63c249443d295a8d911ccddbcd58869
2026-12-03 15:38:59 UTC  CROP  X03 X03_c01.jpg scan_box=245,1360,680,1475 size=700x185 on=G04
2026-12-03 15:40:31 UTC  APPLY  places=9 changed=12 page_sha256=9454e995c0094ca53792fe957e3ad7f31e4cd1f7c33c7bef3cbcaf723c7c9812 answers_sha256=bb9e01ffa63cdccc78c75a637865d3f28364f52a66c1bfef2a765495780dc0a3 unknown_commands=0
2026-12-03 15:40:31 UTC  DONE  all conditions hold
```
