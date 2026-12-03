# How the run worked: Q157x3_22_157-3_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_22_157-3_111

Page: cote 157-3, scan 111. Written by tools/done.py from out/progress.log, 2026-12-03 17:35:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:26:42 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=21
2026-12-03 17:27:49 UTC  CROP  P01 P01_c01.jpg scan_box=1039,276,1153,335 size=700x362
2026-12-03 17:27:50 UTC  CROP  P01 P01_c02.jpg scan_box=1203,333,1369,395 size=700x261
2026-12-03 17:27:50 UTC  CROP  P02 P02_c01.jpg scan_box=1498,485,1623,587 size=700x571
2026-12-03 17:27:50 UTC  CROP  P08 P08_c01.jpg scan_box=1312,837,1523,934 size=700x322
2026-12-03 17:27:50 UTC  CROP  P16 P16_c01.jpg scan_box=1137,1886,1302,1957 size=700x301
2026-12-03 17:27:51 UTC  CROP  P17 P17_c01.jpg scan_box=405,2000,587,2097 size=700x373
2026-12-03 17:27:51 UTC  CROP  P17 P17_c02.jpg scan_box=706,1991,822,2074 size=700x501
2026-12-03 17:27:51 UTC  CROP  P21 P21_c01.jpg scan_box=1088,2177,1583,2253 size=700x107
2026-12-03 17:27:51 UTC  CROP  X01 X01_c01.jpg scan_box=1392,1599,1532,1669 size=700x350 on=G03
2026-12-03 17:27:52 UTC  CROP  X02 X02_c01.jpg scan_box=1013,895,1124,980 size=700x536 on=G02
2026-12-03 17:29:02 UTC  READINGS  places=6 letters=6 seen_sha256=ec77ae677cac5106573a166cea35dc52003683e38fda157396d7f041a44ef138
2026-12-03 17:29:55 UTC  CROP  P15 P15_c01.jpg scan_box=986,1610,1152,1701 size=700x384 on=G03
2026-12-03 17:34:39 UTC  APPLY  places=6 changed=4 page_sha256=a0c9b074c279b0524843718392d1a58967d9cc86320be5ab554a830530a73af3 answers_sha256=c7822e3f5c46eff03483c68e5854951c745286cf6fcf5db068870a93cdf1a155 unknown_commands=0
2026-12-03 17:34:40 UTC  DONE  all conditions hold
2026-12-03 17:35:08 UTC  DONE  all conditions hold
```
