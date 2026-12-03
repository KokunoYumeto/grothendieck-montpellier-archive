# How the run worked: Q156x8_24_156-8_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_24_156-8_120

Page: cote 156-8, scan 120. Written by tools/done.py from out/progress.log, 2026-12-03 15:19:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P07 (none (G02 x0.97)).

## The log

```
2026-12-03 15:14:37 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=13
2026-12-03 15:15:07 UTC  CROP  P02 P02_c01.jpg scan_box=297,1184,806,1250 size=700x91
2026-12-03 15:15:07 UTC  CROP  P06 P06_c01.jpg scan_box=1288,1242,1400,1317 size=700x469
2026-12-03 15:15:08 UTC  CROP  P09 P09_c01.jpg scan_box=599,1421,829,1491 size=700x213
2026-12-03 15:15:08 UTC  CROP  P10 P10_c01.jpg scan_box=1379,1403,1518,1463 size=700x302
2026-12-03 15:15:08 UTC  CROP  P11 P11_c01.jpg scan_box=486,1499,656,1583 size=700x346
2026-12-03 15:15:08 UTC  CROP  P12 P12_c01.jpg scan_box=520,1585,960,1721 size=700x216
2026-12-03 15:15:08 UTC  CROP  P12 P12_c02.jpg scan_box=955,1587,1296,1678 size=700x187
2026-12-03 15:15:09 UTC  CROP  P13 P13_c01.jpg scan_box=794,1874,1091,1984 size=700x259
2026-12-03 15:16:59 UTC  READINGS  places=8 letters=16 seen_sha256=6775573ad0e5e239a42cd076e6749c42bbf98911ac9e0472be001a77060c0dac
2026-12-03 15:18:28 UTC  CROP  P12 P12_c03.jpg scan_box=598,1610,703,1671 size=700x407
2026-12-03 15:18:28 UTC  CROP  X01 X01_c01.jpg scan_box=374,553,901,689 size=700x181 on=page.jpg
2026-12-03 15:18:29 UTC  CROP  X02 X02_c01.jpg scan_box=267,820,1343,1183 size=700x236 on=page.jpg
2026-12-03 15:19:22 UTC  APPLY  places=8 changed=7 page_sha256=6ef9202d1729a381afcc86bc2c5fc25eae500963d2d8bc8420acda32a4916cbd answers_sha256=d63fa6bd1e6252ed962662dd3a64a3c3d987f05f7df4f7f9c2b376f33e9060ef unknown_commands=0
2026-12-03 15:19:22 UTC  DONE  all conditions hold
```
