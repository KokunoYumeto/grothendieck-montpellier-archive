# How the run worked: Q157x4_36_157-4_180

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_36_157-4_180

Page: cote 157-4, scan 180. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:44 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=24
2026-12-03 15:29:36 UTC  CROP  P01 P01_c01.jpg scan_box=216,122,400,198 size=700x289
2026-12-03 15:29:37 UTC  CROP  P02 P02_c01.jpg scan_box=422,184,500,249 size=700x583
2026-12-03 15:29:37 UTC  CROP  P03 P03_c01.jpg scan_box=1193,710,1528,817 size=700x224
2026-12-03 15:29:37 UTC  CROP  P03 P03_c02.jpg scan_box=545,661,1620,817 size=700x102
2026-12-03 15:29:38 UTC  CROP  P04 P04_c01.jpg scan_box=239,1144,334,1237 size=700x685
2026-12-03 15:29:38 UTC  CROP  P06 P06_c01.jpg scan_box=1221,1002,1516,1116 size=700x271
2026-12-03 15:29:38 UTC  CROP  P07 P07_c01.jpg scan_box=1514,1025,1657,1099 size=700x362
2026-12-03 15:29:38 UTC  CROP  P09 P09_c01.jpg scan_box=642,1151,922,1270 size=700x298
2026-12-03 15:29:38 UTC  CROP  P11 P11_c01.jpg scan_box=718,1238,895,1345 size=700x423
2026-12-03 15:29:39 UTC  CROP  P14 P14_c01.jpg scan_box=291,1519,560,1596 size=700x200
2026-12-03 15:29:40 UTC  CROP  P16 P16_c01.jpg scan_box=1125,1450,1320,1538 size=700x316 on=G03
2026-12-03 15:29:40 UTC  CROP  P23 P23_c01.jpg scan_box=368,2013,649,2109 size=700x239
2026-12-03 15:29:40 UTC  CROP  P24 P24_c01.jpg scan_box=894,2147,1558,2261 size=700x120
2026-12-03 15:30:46 UTC  READINGS  places=12 letters=12 seen_sha256=c4abd8c129ceccee25c5f93c03560602231ee8ebe962d63ff3c074d34098c2e4
2026-12-03 15:31:43 UTC  CROP  P03 P03_c03.jpg scan_box=642,914,1100,1037 size=700x188
2026-12-03 15:33:11 UTC  CROP  X01 X01_c01.jpg scan_box=1158,1606,1352,1720 size=700x411 on=G03
2026-12-03 15:34:15 UTC  APPLY  places=12 changed=10 page_sha256=2339d491fa3802042a5e84af82a949beb218a35c999a97e933feb6d64eab5af0 answers_sha256=0ace7beae047a6a62266710cc885da4d2a90651e1aefe29332ecd1e500bdaf55 unknown_commands=0
2026-12-03 15:34:15 UTC  DONE  all conditions hold
```
