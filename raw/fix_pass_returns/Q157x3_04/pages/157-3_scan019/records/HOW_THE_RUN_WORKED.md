# How the run worked: Q157x3_04_157-3_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_04_157-3_019

Page: cote 157-3, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:53 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=22
2026-12-03 15:37:33 UTC  CROP  P01 P01_c01.jpg scan_box=1151,155,1606,299 size=700x222 on=page.jpg
2026-12-03 15:37:33 UTC  CROP  P02 P02_c01.jpg scan_box=476,351,937,470 size=700x181
2026-12-03 15:37:33 UTC  CROP  P04 P04_c01.jpg scan_box=974,583,1582,732 size=700x172
2026-12-03 15:37:34 UTC  CROP  P07 P07_c01.jpg scan_box=261,1134,699,1262 size=700x205 on=G03
2026-12-03 15:37:34 UTC  CROP  P08 P08_c01.jpg scan_box=660,1101,803,1204 size=700x504
2026-12-03 15:37:34 UTC  CROP  P11 P11_c01.jpg scan_box=1351,1130,1470,1210 size=700x471
2026-12-03 15:37:35 UTC  CROP  P15 P15_c01.jpg scan_box=570,1564,887,1665 size=700x223
2026-12-03 15:37:35 UTC  CROP  P16 P16_c01.jpg scan_box=1418,1482,1672,1589 size=700x295
2026-12-03 15:37:35 UTC  CROP  P17 P17_c01.jpg scan_box=507,1638,701,1746 size=700x390
2026-12-03 15:37:36 UTC  CROP  P20 P20_c01.jpg scan_box=459,1995,576,2089 size=700x562
2026-12-03 15:37:36 UTC  CROP  P21 P21_c01.jpg scan_box=582,2058,1000,2183 size=700x209
2026-12-03 15:37:36 UTC  CROP  P22 P22_c01.jpg scan_box=1201,2188,1308,2265 size=700x504
2026-12-03 15:37:36 UTC  CROP  P24 P24_c01.jpg scan_box=0,1019,359,1568 size=458x700 on=G02
2026-12-03 15:37:37 UTC  CROP  P25 P25_c01.jpg scan_box=17,1349,379,1954 size=419x700 on=G03
2026-12-03 15:39:46 UTC  CROP  P03 P03_c01.jpg scan_box=703,718,825,784 size=700x379
2026-12-03 15:39:47 UTC  CROP  P21 P21_c02.jpg scan_box=685,2070,819,2169 size=700x517
2026-12-03 15:39:47 UTC  CROP  P24 P24_c02.jpg scan_box=46,1255,311,1628 size=497x700 on=G03
2026-12-03 15:39:47 UTC  CROP  P25 P25_c02.jpg scan_box=148,1375,371,1746 size=421x700 on=G03
2026-12-03 15:41:21 UTC  READINGS  places=15 letters=15 seen_sha256=4587ee26628182270d292c573fe6b133468ce345b76614c1bb3d12c93955797c
2026-12-03 15:46:39 UTC  APPLY  places=15 changed=15 page_sha256=55c747d251b001ab12093a47cb8c9a3b39dfe2e79b9a539308e2857ef222f55f answers_sha256=b5d36a5800e7a88a405b178718f0049af88ffb088304a2f20b43a00ac3e76e61 unknown_commands=1
2026-12-03 15:46:39 UTC  DONE  all conditions hold
2026-12-03 15:47:34 UTC  APPLY  places=15 changed=15 page_sha256=0219a44f7245b2bd018d5dfbc6c2187a5e8ef84dc407cad00e34b54678ae1bd0 answers_sha256=17b8a79ce4c48e94898af3716317dd20acf4108c4021317a7449d0efe6abc287 unknown_commands=0
2026-12-03 15:47:34 UTC  DONE  all conditions hold
```
