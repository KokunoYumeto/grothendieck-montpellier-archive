# How the run worked: Q157x4_41_157-4_206

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_41_157-4_206

Page: cote 157-4, scan 206. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:42:04 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=24
2026-12-03 20:42:13 UTC  CROP  P02 P02_c01.jpg scan_box=512,235,990,328 size=700x136
2026-12-03 20:42:14 UTC  CROP  P03 P03_c01.jpg scan_box=658,322,872,421 size=700x324
2026-12-03 20:42:14 UTC  CROP  P05 P05_c01.jpg scan_box=629,411,987,501 size=700x176
2026-12-03 20:42:14 UTC  CROP  P08 P08_c01.jpg scan_box=938,771,1349,880 size=700x186
2026-12-03 20:42:14 UTC  CROP  P11 P11_c01.jpg scan_box=810,945,1108,1095 size=700x352
2026-12-03 20:42:14 UTC  CROP  P13 P13_c01.jpg scan_box=503,1349,713,1451 size=700x340
2026-12-03 20:42:14 UTC  CROP  P16 P16_c01.jpg scan_box=912,1522,1130,1608 size=700x276
2026-12-03 20:42:14 UTC  CROP  P18 P18_c01.jpg scan_box=1462,1523,1565,1631 size=668x700
2026-12-03 20:42:14 UTC  CROP  P19 P19_c01.jpg scan_box=1078,1844,1393,1956 size=700x249 on=G04
2026-12-03 20:42:14 UTC  CROP  P21 P21_c01.jpg scan_box=566,2101,786,2195 size=700x299
2026-12-03 20:42:14 UTC  CROP  X01 X01_c01.jpg scan_box=235,69,641,174 size=700x181 on=G01
2026-12-03 20:42:14 UTC  CROP  X02 X02_c01.jpg scan_box=508,1096,954,1364 size=700x421 on=G02
2026-12-03 20:42:30 UTC  READINGS  places=10 letters=10 seen_sha256=dec601c53a34ba3a7b332a3c9a9b658fbc4f54c0a30bb8b3659a1085e391d56c
2026-12-03 20:43:05 UTC  APPLY  places=10 changed=7 page_sha256=732c0aaa48d4a8e9a06701367191bb9a62b4e731ee5bc44e78f700bd2465bbfe answers_sha256=416d53cc92adc1d89c0dfc55e182ac6d5122dfe2905a8dcc60d7ab8f9c9f5e8d unknown_commands=1
2026-12-03 20:43:05 UTC  DONE  all conditions hold
2026-12-03 20:45:39 UTC  DONE  all conditions hold
```
