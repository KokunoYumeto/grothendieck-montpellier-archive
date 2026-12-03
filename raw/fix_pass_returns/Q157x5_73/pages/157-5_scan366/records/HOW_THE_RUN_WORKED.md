# How the run worked: Q157x5_73_157-5_366

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_73_157-5_366

Page: cote 157-5, scan 366. Written by tools/done.py from out/progress.log, 2026-12-03 17:27:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:23:32 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=20
2026-12-03 17:24:07 UTC  CROP  P01 P01_c01.jpg scan_box=93,19,405,92 size=700x164
2026-12-03 17:24:07 UTC  CROP  P02 P02_c01.jpg scan_box=208,61,300,157 size=671x700
2026-12-03 17:24:08 UTC  CROP  P10 P10_c01.jpg scan_box=754,355,967,472 size=700x385
2026-12-03 17:24:08 UTC  CROP  P13 P13_c01.jpg scan_box=744,390,1283,697 size=700x399
2026-12-03 17:24:08 UTC  CROP  P13 P13_c02.jpg scan_box=527,786,843,967 size=700x401
2026-12-03 17:24:08 UTC  CROP  P14 P14_c01.jpg scan_box=582,1464,788,1563 size=700x336
2026-12-03 17:24:09 UTC  CROP  P14 P14_c02.jpg scan_box=1149,1369,1287,1479 size=700x558
2026-12-03 17:24:09 UTC  CROP  P18 P18_c01.jpg scan_box=776,1944,1266,2112 size=700x240
2026-12-03 17:24:09 UTC  CROP  P19 P19_c01.jpg scan_box=1362,1943,1543,2031 size=700x340
2026-12-03 17:24:09 UTC  CROP  P20 P20_c01.jpg scan_box=651,2106,1227,2273 size=700x203
2026-12-03 17:25:23 UTC  READINGS  places=8 letters=8 seen_sha256=b12b644a32ae98aa33aa20179cba6d5f48564580b95fc432be1668e25a693a6e
2026-12-03 17:25:54 UTC  CROP  P14 P14_c03.jpg scan_box=235,1520,342,1619 size=700x648
2026-12-03 17:27:26 UTC  APPLY  places=8 changed=4 page_sha256=b000cc1dccc6acfe613a3de9782437e8a7ff5233e3b8a8c64c787b00a0c3b2b9 answers_sha256=5e0fdbe986a7c2b48b8d6995b2e240fa72294695fb7f4de0dfbe43f588d13719 unknown_commands=0
2026-12-03 17:27:26 UTC  DONE  all conditions hold
```
