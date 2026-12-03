# How the run worked: Q157x3_46_157-3_227

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_46_157-3_227

Page: cote 157-3, scan 227. Written by tools/done.py from out/progress.log, 2026-12-03 18:48:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:43:18 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=17
2026-12-03 18:44:19 UTC  CROP  P02 P02_c01.jpg scan_box=1550,269,1673,357 size=700x501
2026-12-03 18:44:19 UTC  CROP  P03 P03_c01.jpg scan_box=410,518,654,633 size=700x330
2026-12-03 18:44:19 UTC  CROP  P04 P04_c01.jpg scan_box=827,446,1170,527 size=700x165
2026-12-03 18:44:19 UTC  CROP  P06 P06_c01.jpg scan_box=622,765,1062,885 size=700x191
2026-12-03 18:44:19 UTC  CROP  P07 P07_c01.jpg scan_box=249,881,386,963 size=700x419
2026-12-03 18:44:20 UTC  CROP  P14 P14_c01.jpg scan_box=294,1606,625,1707 size=700x214 on=G03
2026-12-03 18:44:20 UTC  CROP  P14 P14_c02.jpg scan_box=720,1586,1026,1666 size=700x183 on=G03
2026-12-03 18:44:20 UTC  CROP  P16 P16_c01.jpg scan_box=1529,1637,1667,1700 size=700x320
2026-12-03 18:45:03 UTC  CROP  P02 P02_c02.jpg scan_box=1580,200,1668,337 size=450x700
2026-12-03 18:45:30 UTC  READINGS  places=7 letters=7 seen_sha256=f061ab53ec3b52753db248831fdac8ad6b2c6472eb35e71f2649e3b3d75f128f
2026-12-03 18:47:21 UTC  CROP  X01 X01_c01.jpg scan_box=881,507,961,572 size=700x569 on=G01
2026-12-03 18:48:32 UTC  APPLY  places=7 changed=8 page_sha256=4922d751a36271021f7b1af6bd94eaf8cf5851c7801ed0403abc3b95e658cef4 answers_sha256=97bbd3b300e5b5384176c71235a7ffa73cd27a5812b0ad41645e1e825b0d758c unknown_commands=0
2026-12-03 18:48:32 UTC  DONE  all conditions hold
```
