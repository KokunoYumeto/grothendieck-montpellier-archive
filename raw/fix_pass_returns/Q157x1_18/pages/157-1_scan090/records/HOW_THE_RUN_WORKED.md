# How the run worked: Q157x1_18_157-1_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_18_157-1_090

Page: cote 157-1, scan 90. Written by tools/done.py from out/progress.log, 2026-12-03 19:01:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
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
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:43:00 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=15
2026-12-03 18:43:45 UTC  CROP  P01 P01_c01.jpg scan_box=1390,606,1550,693 size=700x381
2026-12-03 18:43:45 UTC  CROP  P11 P11_c01.jpg scan_box=783,1801,1134,1898 size=700x193
2026-12-03 18:43:45 UTC  CROP  P12 P12_c01.jpg scan_box=1362,1794,1608,1896 size=700x290
2026-12-03 18:43:46 UTC  CROP  P13 P13_c01.jpg scan_box=230,2063,487,2200 size=700x373
2026-12-03 18:43:46 UTC  CROP  P15 P15_c01.jpg scan_box=982,2102,1114,2195 size=700x493
2026-12-03 18:43:46 UTC  CROP  P16 P16_c01.jpg scan_box=19,1125,339,1452 size=685x700 on=page.jpg
2026-12-03 18:43:46 UTC  CROP  P16 P16_c02.jpg scan_box=15,1368,435,1708 size=700x567 on=page.jpg
2026-12-03 18:43:46 UTC  CROP  P17 P17_c01.jpg scan_box=31,1873,256,2132 size=608x700 on=G03
2026-12-03 18:45:54 UTC  READINGS  places=7 letters=7 seen_sha256=c4951c392b915e3660d8b46f9b536bad4c1c41b8ccb420b9cb8453150af99d00
2026-12-03 18:47:53 UTC  CROP  P16 P16_c03.jpg scan_box=112,1464,209,1566 size=666x700
2026-12-03 18:47:54 UTC  CROP  X01 X01_c01.jpg scan_box=985,1944,1115,2028 size=700x452 on=G03
2026-12-03 18:50:03 UTC  APPLY  places=7 changed=7 page_sha256=c31d0faae11949679afaa28da459031c8ff5f03955c3636904aa053c8f93defa answers_sha256=dc7fb90b2bd5f23f12aa7ed03d1c32525e78ddbfa3e9852da500548dd3eda04f unknown_commands=1
2026-12-03 18:50:03 UTC  DONE  all conditions hold
2026-12-03 18:50:26 UTC  APPLY  places=7 changed=7 page_sha256=6afb99155318ecbdae74ec1ceab112a5041a4773022019abbff8cb2481810284 answers_sha256=daff2d4c88cc2ad2828433a496f82c05d4e2867ebe5b1cb61bc82222c465480a unknown_commands=0
2026-12-03 18:50:26 UTC  DONE  all conditions hold
2026-12-03 19:01:35 UTC  DONE  all conditions hold
```
