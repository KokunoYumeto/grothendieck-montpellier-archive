# How the run worked: Q157x5a_20_157-5_626

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_20_157-5_626

Page: cote 157-5, scan 626. Written by tools/done.py from out/progress.log, 2026-12-03 18:38:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:33:09 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=17
2026-12-03 18:34:07 UTC  CROP  P01 P01_c01.jpg scan_box=482,48,586,109 size=700x411
2026-12-03 18:34:07 UTC  CROP  P02 P02_c01.jpg scan_box=401,88,966,251 size=700x202
2026-12-03 18:34:08 UTC  CROP  P03 P03_c01.jpg scan_box=356,284,457,362 size=700x541
2026-12-03 18:34:08 UTC  CROP  P05 P05_c01.jpg scan_box=1416,342,1661,439 size=700x277
2026-12-03 18:34:09 UTC  CROP  P07 P07_c01.jpg scan_box=1317,407,1455,489 size=700x416
2026-12-03 18:34:09 UTC  CROP  P08 P08_c01.jpg scan_box=923,468,1021,548 size=700x571
2026-12-03 18:34:10 UTC  CROP  P10 P10_c01.jpg scan_box=1086,686,1182,787 size=665x700
2026-12-03 18:34:10 UTC  CROP  P11 P11_c01.jpg scan_box=707,798,847,875 size=700x385
2026-12-03 18:34:11 UTC  CROP  P13 P13_c01.jpg scan_box=911,975,1114,1144 size=700x583
2026-12-03 18:34:11 UTC  CROP  P14 P14_c01.jpg scan_box=380,1097,937,1260 size=700x205
2026-12-03 18:34:12 UTC  CROP  P15 P15_c01.jpg scan_box=575,1837,982,2059 size=700x382
2026-12-03 18:34:12 UTC  CROP  P15 P15_c02.jpg scan_box=1055,1830,1663,2015 size=700x213
2026-12-03 18:34:12 UTC  CROP  P16 P16_c01.jpg scan_box=732,2131,869,2212 size=700x414
2026-12-03 18:34:13 UTC  CROP  P17 P17_c01.jpg scan_box=1391,2176,1516,2257 size=700x454
2026-12-03 18:35:15 UTC  CROP  P15 P15_c03.jpg scan_box=937,1468,1148,1626 size=700x524
2026-12-03 18:36:00 UTC  READINGS  places=13 letters=13 seen_sha256=95811f306e2012860c338162938e205fb07bb4bc0854e793d510adbc5c3e84e4
2026-12-03 18:36:54 UTC  CROP  X01 X01_c01.jpg scan_box=1150,745,1301,847 size=700x473 on=G02
2026-12-03 18:36:55 UTC  CROP  X02 X02_c01.jpg scan_box=217,1422,392,1536 size=700x456 on=G03
2026-12-03 18:36:55 UTC  CROP  X03 X03_c01.jpg scan_box=855,854,1217,947 size=700x180 on=G02
2026-12-03 18:36:55 UTC  CROP  X04 X04_c01.jpg scan_box=563,327,822,408 size=700x219 on=G01
2026-12-03 18:38:41 UTC  APPLY  places=13 changed=10 page_sha256=8cd9d37323839aacd92a896b407caad8bac51e4b164fd0b120d26d2bf6288fb1 answers_sha256=07260651181250c3cc3010d4158cb26226f87748dfa7aff06895fdd79a7f65c3 unknown_commands=0
2026-12-03 18:38:41 UTC  DONE  all conditions hold
```
