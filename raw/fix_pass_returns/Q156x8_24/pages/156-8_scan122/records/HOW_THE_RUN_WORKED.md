# How the run worked: Q156x8_24_156-8_122

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_24_156-8_122

Page: cote 156-8, scan 122. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:04 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=24
2026-12-03 15:28:03 UTC  CROP  P04 P04_c01.jpg scan_box=549,301,856,378 size=700x176
2026-12-03 15:28:04 UTC  CROP  P04 P04_c02.jpg scan_box=1259,286,1538,368 size=700x206
2026-12-03 15:28:04 UTC  CROP  P07 P07_c01.jpg scan_box=537,537,1000,626 size=700x135
2026-12-03 15:28:04 UTC  CROP  P07 P07_c02.jpg scan_box=949,523,1377,607 size=700x137
2026-12-03 15:28:04 UTC  CROP  P08 P08_c01.jpg scan_box=345,594,781,684 size=700x144
2026-12-03 15:28:05 UTC  CROP  P09 P09_c01.jpg scan_box=687,771,1272,853 size=700x98
2026-12-03 15:28:05 UTC  CROP  P12 P12_c01.jpg scan_box=1100,965,1644,1044 size=700x102
2026-12-03 15:28:05 UTC  CROP  P13 P13_c01.jpg scan_box=1084,1072,1354,1131 size=700x153
2026-12-03 15:28:05 UTC  CROP  P14 P14_c01.jpg scan_box=339,1174,759,1245 size=700x118
2026-12-03 15:28:06 UTC  CROP  P15 P15_c01.jpg scan_box=1449,1146,1636,1214 size=700x255
2026-12-03 15:28:06 UTC  CROP  P16 P16_c01.jpg scan_box=692,1242,778,1295 size=700x431
2026-12-03 15:28:06 UTC  CROP  P19 P19_c01.jpg scan_box=629,1644,989,1781 size=700x266
2026-12-03 15:28:06 UTC  CROP  P20 P20_c01.jpg scan_box=1391,1685,1545,1743 size=700x264
2026-12-03 15:28:07 UTC  CROP  P23 P23_c01.jpg scan_box=807,1791,1104,1860 size=700x163
2026-12-03 15:28:07 UTC  CROP  P24 P24_c01.jpg scan_box=640,1945,927,2085 size=700x341
2026-12-03 15:29:17 UTC  READINGS  places=13 letters=23 seen_sha256=c504ee18f6499e6863079467619a6851e8e7ea8ebdd989b1a7512c89ae1fc780
2026-12-03 15:29:54 UTC  CROP  P09 P09_c02.jpg scan_box=1269,651,1466,713 size=700x220
2026-12-03 15:30:48 UTC  CROP  X01 X01_c01.jpg scan_box=1353,659,1468,708 size=700x298 on=G02
2026-12-03 15:31:35 UTC  APPLY  places=13 changed=6 page_sha256=d93e68e7b52c7398fa82d19d11b8c4085a2e72a15e16aa48e36d2f810ee32a3d answers_sha256=d9b3f5cba2b4f1d5ac85d9e5bfa8a2b1a3a278d517fae7c08aa081b17864b9ef unknown_commands=0
2026-12-03 15:31:35 UTC  DONE  all conditions hold
```
