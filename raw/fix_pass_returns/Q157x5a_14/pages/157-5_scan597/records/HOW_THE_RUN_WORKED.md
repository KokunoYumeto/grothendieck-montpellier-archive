# How the run worked: Q157x5a_14_157-5_597

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_14_157-5_597

Page: cote 157-5, scan 597. Written by tools/done.py from out/progress.log, 2026-12-03 20:22:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 6 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:16:47 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=31
2026-12-03 20:16:56 UTC  CROP  P01 P01_c01.jpg scan_box=694,25,813,104 size=700x465
2026-12-03 20:16:56 UTC  CROP  P02 P02_c01.jpg scan_box=1362,106,1466,189 size=700x559
2026-12-03 20:16:56 UTC  CROP  P03 P03_c01.jpg scan_box=244,224,529,347 size=700x302
2026-12-03 20:16:56 UTC  CROP  P04 P04_c01.jpg scan_box=1074,204,1178,282 size=700x525
2026-12-03 20:16:56 UTC  CROP  P06 P06_c01.jpg scan_box=611,384,1063,516 size=700x204
2026-12-03 20:16:56 UTC  CROP  P06 P06_c02.jpg scan_box=1087,358,1666,504 size=700x177
2026-12-03 20:16:56 UTC  CROP  P07 P07_c01.jpg scan_box=430,494,1086,671 size=700x189
2026-12-03 20:16:56 UTC  CROP  P09 P09_c01.jpg scan_box=1209,1260,1676,1394 size=700x201
2026-12-03 20:16:57 UTC  CROP  P10 P10_c01.jpg scan_box=422,915,563,1054 size=700x690
2026-12-03 20:16:57 UTC  CROP  P12 P12_c01.jpg scan_box=229,995,1084,1169 size=700x142
2026-12-03 20:17:05 UTC  CROP  P09 P09_c02.jpg scan_box=986,660,1524,820 size=700x208
2026-12-03 20:17:06 UTC  CROP  P13 P13_c01.jpg scan_box=713,1045,1630,1210 size=700x126
2026-12-03 20:17:06 UTC  CROP  P13 P13_c02.jpg scan_box=229,1158,1360,1346 size=700x116
2026-12-03 20:17:06 UTC  CROP  P17 P17_c01.jpg scan_box=229,1464,903,1593 size=700x134
2026-12-03 20:17:06 UTC  CROP  P18 P18_c01.jpg scan_box=236,1575,573,1712 size=700x285
2026-12-03 20:17:06 UTC  CROP  P21 P21_c01.jpg scan_box=1455,1461,1667,1588 size=700x419
2026-12-03 20:17:06 UTC  CROP  P22 P22_c01.jpg scan_box=233,1572,1669,1987 size=700x202
2026-12-03 20:17:06 UTC  CROP  P23 P23_c01.jpg scan_box=1070,1756,1669,1907 size=700x176
2026-12-03 20:17:06 UTC  CROP  P24 P24_c01.jpg scan_box=1221,1891,1594,1990 size=700x186
2026-12-03 20:17:06 UTC  CROP  P25 P25_c01.jpg scan_box=173,2168,281,2289 size=625x700
2026-12-03 20:17:14 UTC  CROP  P27 P27_c01.jpg scan_box=501,2012,1635,2269 size=700x159
2026-12-03 20:17:32 UTC  READINGS  places=18 letters=18 seen_sha256=1a2c2c52a8a2abbd864967081e2779cc944b49132e258966ad8c364a24f09efc
2026-12-03 20:18:19 UTC  APPLY  places=18 changed=7 page_sha256=758dd6d3c7040bd4289ce15acc0824bb2aefe5cf5371aee52105ba2e0f6878c1 answers_sha256=ee75a1d0d6f289f27e97be153e87cded7717fb77fabd07c42e8cff8c64a4e24f unknown_commands=0
2026-12-03 20:18:19 UTC  DONE  all conditions hold
2026-12-03 20:22:32 UTC  DONE  all conditions hold
```
