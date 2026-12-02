# How the run worked: Q80_02_80_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_02_80_011

Page: cote 80, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:25:07 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=19
2026-12-02 09:25:55 UTC  CROP  P01 P01_c01.jpg scan_box=549,18,746,86 size=700x242
2026-12-02 09:25:56 UTC  CROP  P03 P03_c01.jpg scan_box=1187,22,1397,94 size=700x240
2026-12-02 09:25:56 UTC  CROP  P04 P04_c01.jpg scan_box=295,114,472,201 size=700x344
2026-12-02 09:25:56 UTC  CROP  P05 P05_c01.jpg scan_box=454,180,657,238 size=700x200
2026-12-02 09:25:56 UTC  CROP  P06 P06_c01.jpg scan_box=981,122,1203,285 size=700x514
2026-12-02 09:25:56 UTC  CROP  P06 P06_c02.jpg scan_box=979,282,1141,399 size=700x506
2026-12-02 09:25:56 UTC  CROP  P09 P09_c01.jpg scan_box=322,558,655,655 size=700x204
2026-12-02 09:25:57 UTC  CROP  P11 P11_c01.jpg scan_box=327,957,992,1080 size=700x129
2026-12-02 09:25:57 UTC  CROP  P12 P12_c01.jpg scan_box=880,1080,1068,1164 size=700x313
2026-12-02 09:25:57 UTC  CROP  P13 P13_c01.jpg scan_box=364,1186,595,1369 size=700x555
2026-12-02 09:25:57 UTC  CROP  P14 P14_c01.jpg scan_box=697,1250,797,1311 size=700x427
2026-12-02 09:25:57 UTC  CROP  P15 P15_c01.jpg scan_box=350,1416,661,1517 size=700x227
2026-12-02 09:25:57 UTC  CROP  P16 P16_c01.jpg scan_box=373,1542,647,1776 size=700x598
2026-12-02 09:25:57 UTC  CROP  P16 P16_c02.jpg scan_box=386,1776,632,1938 size=700x461
2026-12-02 09:25:58 UTC  CROP  P17 P17_c01.jpg scan_box=682,2001,964,2083 size=700x204
2026-12-02 09:25:58 UTC  CROP  P19 P19_c01.jpg scan_box=897,2092,965,2166 size=643x700
2026-12-02 09:27:19 UTC  READINGS  places=14 letters=27 seen_sha256=461a410cf12cfc4737820a3b9135ae3c593942e8c5a3f4839a5e6ad72ccb20f1
2026-12-02 09:29:18 UTC  CROP  X01 X01_c01.jpg scan_box=1187,22,1397,94 size=700x240 on=G01
2026-12-02 09:29:19 UTC  CROP  X02 X02_c01.jpg scan_box=780,464,1128,548 size=700x169 on=G02
2026-12-02 09:29:19 UTC  CROP  P11 P11_c02.jpg scan_box=839,976,994,1044 size=700x307
2026-12-02 09:29:19 UTC  CROP  P06 P06_c03.jpg scan_box=951,650,1177,732 size=700x254 on=G03
2026-12-02 09:32:12 UTC  APPLY  places=14 changed=9 page_sha256=a841c55978c9381df04d02db382d16a7b2484878adf358cac24395da16cfe327 answers_sha256=4fd34a160ccac04adc74c142bb794d4ded2ade38f9b41a088d49bc45d03e493d unknown_commands=0
2026-12-02 09:32:12 UTC  DONE  all conditions hold
2026-12-02 09:46:21 UTC  READINGS  places=14 letters=27 seen_sha256=b00c5e788ce40099b51b33a0dbaa5517c8f5b80de19c9573878ce92f23e011ab
2026-12-02 09:46:21 UTC  APPLY  places=14 changed=9 page_sha256=a841c55978c9381df04d02db382d16a7b2484878adf358cac24395da16cfe327 answers_sha256=4fd34a160ccac04adc74c142bb794d4ded2ade38f9b41a088d49bc45d03e493d unknown_commands=0
2026-12-02 09:46:21 UTC  DONE  all conditions hold
2026-12-02 09:51:44 UTC  DONE  all conditions hold
```
