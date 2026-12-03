# How the run worked: Q157x5a_06_157-5_557

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_06_157-5_557

Page: cote 157-5, scan 557. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:45 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=18
2026-12-03 15:35:44 UTC  CROP  P01 P01_c01.jpg scan_box=975,179,1280,293 size=700x262
2026-12-03 15:35:44 UTC  CROP  P02 P02_c01.jpg scan_box=1391,352,1667,463 size=700x282
2026-12-03 15:35:45 UTC  CROP  P03 P03_c01.jpg scan_box=821,814,1114,926 size=700x268
2026-12-03 15:35:45 UTC  CROP  P04 P04_c01.jpg scan_box=1391,905,1625,1024 size=700x356
2026-12-03 15:35:45 UTC  CROP  P07 P07_c01.jpg scan_box=784,1399,936,1477 size=700x359
2026-12-03 15:35:46 UTC  CROP  P13 P13_c01.jpg scan_box=1301,1693,1503,1778 size=700x295
2026-12-03 15:35:46 UTC  CROP  P14 P14_c01.jpg scan_box=1508,1682,1594,1766 size=700x684
2026-12-03 15:35:46 UTC  CROP  P15 P15_c01.jpg scan_box=476,1782,781,1965 size=700x420
2026-12-03 15:35:47 UTC  CROP  P16 P16_c01.jpg scan_box=246,2201,398,2276 size=700x345
2026-12-03 15:35:47 UTC  CROP  P17 P17_c01.jpg scan_box=1336,2136,1468,2253 size=700x620
2026-12-03 15:35:47 UTC  CROP  P18 P18_c01.jpg scan_box=1480,2229,1595,2318 size=700x542
2026-12-03 15:35:47 UTC  CROP  P19 P19_c01.jpg scan_box=15,1659,655,2266 size=700x664 on=page.jpg
2026-12-03 15:35:48 UTC  CROP  X01 X01_c01.jpg scan_box=1194,2139,1292,2208 size=700x493 on=G04
2026-12-03 15:36:48 UTC  CROP  P15 P15_c02.jpg scan_box=422,1827,588,1956 size=700x544
2026-12-03 15:36:49 UTC  CROP  P14 P14_c02.jpg scan_box=1576,1459,1667,1548 size=700x685
2026-12-03 15:37:31 UTC  CROP  P19 P19_c02.jpg scan_box=335,1711,671,1967 size=700x533 on=page.jpg
2026-12-03 15:37:50 UTC  READINGS  places=12 letters=12 seen_sha256=8a3f73f131caf9c00e62834070f96951bc0ea99ece7e29f8233847075985f4cc
2026-12-03 15:41:21 UTC  APPLY  places=12 changed=11 page_sha256=4dbf2f42a47b6119c15b7dffd55a2c847354fcd9890468d6f3b1a02a379a91dc answers_sha256=7d3ea2518632021d8941c88d2bd66827cbb9e1fe0d27607c41c270da5585ba30 unknown_commands=0
2026-12-03 15:41:21 UTC  DONE  all conditions hold
2026-12-03 15:55:51 UTC  DONE  all conditions hold
```
