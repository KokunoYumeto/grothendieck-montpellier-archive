# How the run worked: Q46_11_46_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_11_46_019

Page: cote 46, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 15:41:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:55 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=9
2026-12-03 15:37:09 UTC  CROP  P02 P02_c01.jpg scan_box=1313,304,1589,410 size=700x269
2026-12-03 15:37:10 UTC  CROP  P03 P03_c01.jpg scan_box=673,661,1235,715 size=700x67
2026-12-03 15:37:10 UTC  CROP  P03 P03_c02.jpg scan_box=325,598,872,673 size=700x96
2026-12-03 15:37:11 UTC  CROP  P04 P04_c01.jpg scan_box=1400,613,1583,687 size=700x283
2026-12-03 15:37:12 UTC  CROP  P05 P05_c01.jpg scan_box=1329,691,1430,803 size=631x700
2026-12-03 15:37:12 UTC  CROP  P05 P05_c02.jpg scan_box=764,701,1210,771 size=700x110
2026-12-03 15:37:13 UTC  CROP  P06 P06_c01.jpg scan_box=348,809,555,879 size=700x237
2026-12-03 15:37:13 UTC  CROP  P08 P08_c01.jpg scan_box=1140,887,1624,1006 size=700x172
2026-12-03 15:37:14 UTC  CROP  P10 P10_c01.jpg scan_box=11,369,346,932 size=417x700 on=page.jpg
2026-12-03 15:38:16 UTC  READINGS  places=7 letters=14 seen_sha256=be6cffb754160feee03f3b4123cd29c33edab18e842d1f72215a8e769b3105cb
2026-12-03 15:38:51 UTC  CROP  X01 X01_c01.jpg scan_box=296,64,654,209 size=700x284 on=page.jpg
2026-12-03 15:38:51 UTC  CROP  X02 X02_c01.jpg scan_box=1409,627,1556,685 size=700x276 on=G02
2026-12-03 15:40:47 UTC  APPLY  places=7 changed=4 page_sha256=98c5fab1e01e4644564ef77be5dafc11f50ab524c4ae61307b86bd0e2615a80f answers_sha256=986c9bdb6b1c0d91fa584fcd2ffa7a4c6b2aa1bd763a95ea32a576ab1436c0b5 unknown_commands=0
2026-12-03 15:40:47 UTC  DONE  all conditions hold
2026-12-03 15:41:25 UTC  APPLY  places=7 changed=4 page_sha256=98c5fab1e01e4644564ef77be5dafc11f50ab524c4ae61307b86bd0e2615a80f answers_sha256=3a9906a163e3b156e7198ad1514b4b7a237a3c4488fc7f63fb11f48e7e3a92ea unknown_commands=0
2026-12-03 15:41:25 UTC  DONE  all conditions hold
2026-12-03 15:41:27 UTC  DONE  all conditions hold
```
