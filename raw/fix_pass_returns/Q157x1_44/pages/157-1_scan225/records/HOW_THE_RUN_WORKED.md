# How the run worked: Q157x1_44_157-1_225

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_44_157-1_225

Page: cote 157-1, scan 225. Written by tools/done.py from out/progress.log, 2026-12-03 16:27:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: P07 (none (G02 x0.86)).

## The log

```
2026-12-03 16:09:44 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=20
2026-12-03 16:11:00 UTC  CROP  P01 P01_c01.jpg scan_box=208,52,310,146 size=700x645
2026-12-03 16:11:01 UTC  CROP  P03 P03_c01.jpg scan_box=542,201,731,301 size=700x370
2026-12-03 16:11:01 UTC  CROP  P03 P03_c02.jpg scan_box=735,206,951,304 size=700x318
2026-12-03 16:11:01 UTC  CROP  P08 P08_c01.jpg scan_box=1045,536,1116,622 size=578x700
2026-12-03 16:11:01 UTC  CROP  P09 P09_c01.jpg scan_box=405,664,556,755 size=700x422
2026-12-03 16:11:01 UTC  CROP  P10 P10_c01.jpg scan_box=502,942,760,1020 size=700x212
2026-12-03 16:11:01 UTC  CROP  P10 P10_c02.jpg scan_box=576,1003,881,1082 size=700x181
2026-12-03 16:11:02 UTC  CROP  P10 P10_c03.jpg scan_box=905,967,1127,1057 size=700x284
2026-12-03 16:11:02 UTC  CROP  P12 P12_c01.jpg scan_box=304,1260,405,1344 size=700x582
2026-12-03 16:11:02 UTC  CROP  P13 P13_c01.jpg scan_box=274,1362,482,1463 size=700x340
2026-12-03 16:11:02 UTC  CROP  P16 P16_c01.jpg scan_box=1306,1615,1385,1693 size=700x691
2026-12-03 16:11:02 UTC  CROP  P17 P17_c01.jpg scan_box=532,1849,650,1940 size=700x540
2026-12-03 16:11:03 UTC  CROP  P18 P18_c01.jpg scan_box=918,1795,1014,1894 size=679x700
2026-12-03 16:11:03 UTC  CROP  P19 P19_c01.jpg scan_box=1193,1778,1326,1890 size=700x589
2026-12-03 16:13:19 UTC  READINGS  places=12 letters=12 seen_sha256=d16127fec763ef898ea572ac807f5ea489dd2cef4609d381bec4c55692e2b07c
2026-12-03 16:15:43 UTC  CROP  X01 X01_c01.jpg scan_box=1031,1176,1632,1293 size=700x136 on=G04
2026-12-03 16:17:54 UTC  APPLY  places=12 changed=9 page_sha256=ea9e264d5828a5b6c62acfbdafbac53c6023861b0b2997b997db0149332eddc6 answers_sha256=1d79aeac6d245be7fc211f050016f2661a009a8fe14cee7a1ba5a6f868602398 unknown_commands=0
2026-12-03 16:17:54 UTC  DONE  all conditions hold
2026-12-03 16:27:12 UTC  DONE  all conditions hold
```
