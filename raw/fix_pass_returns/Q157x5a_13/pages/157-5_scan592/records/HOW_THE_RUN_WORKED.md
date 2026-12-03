# How the run worked: Q157x5a_13_157-5_592

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_13_157-5_592

Page: cote 157-5, scan 592. Written by tools/done.py from out/progress.log, 2026-12-03 16:23:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 13 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:15:01 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=22
2026-12-03 16:16:05 UTC  CROP  P02 P02_c01.jpg scan_box=430,183,638,305 size=700x411
2026-12-03 16:16:05 UTC  CROP  P03 P03_c01.jpg scan_box=1343,148,1556,243 size=700x312
2026-12-03 16:16:05 UTC  CROP  P05 P05_c01.jpg scan_box=1319,336,1521,426 size=700x312
2026-12-03 16:16:06 UTC  CROP  P06 P06_c01.jpg scan_box=489,454,648,529 size=700x330
2026-12-03 16:16:06 UTC  CROP  P07 P07_c01.jpg scan_box=1327,531,1411,616 size=692x700
2026-12-03 16:16:06 UTC  CROP  P09 P09_c01.jpg scan_box=785,757,1000,905 size=700x482
2026-12-03 16:16:06 UTC  CROP  P10 P10_c01.jpg scan_box=494,867,1016,1027 size=700x215
2026-12-03 16:16:06 UTC  CROP  P11 P11_c01.jpg scan_box=1186,839,1429,945 size=700x305
2026-12-03 16:16:06 UTC  CROP  P12 P12_c01.jpg scan_box=681,1005,882,1104 size=700x345
2026-12-03 16:16:07 UTC  CROP  P13 P13_c01.jpg scan_box=501,1147,633,1248 size=700x536
2026-12-03 16:16:07 UTC  CROP  P15 P15_c01.jpg scan_box=223,1499,971,1618 size=700x111
2026-12-03 16:16:07 UTC  CROP  P16 P16_c01.jpg scan_box=1441,1307,1659,1431 size=700x398
2026-12-03 16:16:07 UTC  CROP  P17 P17_c01.jpg scan_box=576,1616,975,1730 size=700x200
2026-12-03 16:16:07 UTC  CROP  P17 P17_c02.jpg scan_box=1176,1468,1622,1586 size=700x185
2026-12-03 16:16:08 UTC  CROP  P17 P17_c03.jpg scan_box=1179,1566,1436,1677 size=700x302
2026-12-03 16:16:08 UTC  CROP  P18 P18_c01.jpg scan_box=326,1771,455,1867 size=700x521
2026-12-03 16:16:08 UTC  CROP  P20 P20_c01.jpg scan_box=1140,1958,1266,2055 size=700x539
2026-12-03 16:16:08 UTC  CROP  P22 P22_c01.jpg scan_box=1560,2221,1639,2315 size=588x700
2026-12-03 16:16:08 UTC  CROP  P23 P23_c01.jpg scan_box=22,42,219,305 size=524x700 on=G01
2026-12-03 16:17:58 UTC  READINGS  places=17 letters=17 seen_sha256=4a62947f5cbb464591d7e079b98efd5073d990417fefc40e7ca4424f3b141520
2026-12-03 16:20:13 UTC  CROP  P15 P15_c02.jpg scan_box=555,1482,872,1600 size=700x261
2026-12-03 16:20:13 UTC  CROP  X01 X01_c01.jpg scan_box=480,885,745,1033 size=700x391 on=G02
2026-12-03 16:20:13 UTC  CROP  X02 X02_c01.jpg scan_box=845,610,1275,767 size=700x256 on=G02
2026-12-03 16:23:17 UTC  APPLY  places=17 changed=19 page_sha256=ea486ca2198dfec38af0490e3cb499ac973e43711f1bfb7212a24913ed94dd6a answers_sha256=1f88368337e4a954ddd30811dd4ad0ce0b6a219dc07288042a9c6bce01223b28 unknown_commands=0
2026-12-03 16:23:17 UTC  DONE  all conditions hold
```
