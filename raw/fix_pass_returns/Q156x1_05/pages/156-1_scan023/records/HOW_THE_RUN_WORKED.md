# How the run worked: Q156x1_05_156-1_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_05_156-1_023

Page: cote 156-1, scan 23. Written by tools/done.py from out/progress.log, 2026-12-03 19:33:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:25:19 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=21
2026-12-03 19:26:58 UTC  CROP  P02 P02_c01.jpg scan_box=436,218,509,287 size=700x662
2026-12-03 19:26:59 UTC  CROP  P03 P03_c01.jpg scan_box=628,211,717,293 size=700x645
2026-12-03 19:26:59 UTC  CROP  P07 P07_c01.jpg scan_box=786,519,1009,611 size=700x289
2026-12-03 19:26:59 UTC  CROP  P07 P07_c02.jpg scan_box=1072,523,1394,613 size=700x196
2026-12-03 19:26:59 UTC  CROP  P08 P08_c01.jpg scan_box=1504,569,1641,646 size=700x393
2026-12-03 19:26:59 UTC  CROP  P09 P09_c01.jpg scan_box=1022,733,1167,825 size=700x444
2026-12-03 19:26:59 UTC  CROP  P10 P10_c01.jpg scan_box=323,894,674,994 size=700x199
2026-12-03 19:26:59 UTC  CROP  P11 P11_c01.jpg scan_box=1503,793,1651,897 size=700x492
2026-12-03 19:27:00 UTC  CROP  P13 P13_c01.jpg scan_box=982,1072,1337,1163 size=700x179
2026-12-03 19:27:00 UTC  CROP  P14 P14_c01.jpg scan_box=422,1334,649,1439 size=700x324
2026-12-03 19:27:00 UTC  CROP  P17 P17_c01.jpg scan_box=993,1648,1101,1756 size=700x700
2026-12-03 19:27:00 UTC  CROP  P18 P18_c01.jpg scan_box=1056,1766,1556,1867 size=700x141
2026-12-03 19:27:00 UTC  CROP  P21 P21_c01.jpg scan_box=321,1969,704,2107 size=700x252 on=G04
2026-12-03 19:27:00 UTC  CROP  P22 P22_c01.jpg scan_box=14,639,393,901 size=700x484
2026-12-03 19:27:00 UTC  CROP  P22 P22_c02.jpg scan_box=17,866,380,1173 size=700x592
2026-12-03 19:27:01 UTC  CROP  P22 P22_c03.jpg scan_box=7,1157,324,1879 size=307x700
2026-12-03 19:29:21 UTC  READINGS  places=14 letters=27 seen_sha256=67ca0c6acf965dc8bf3175fc7719a32369b3ccc073f6b25d7e2b575e739ce0ef
2026-12-03 19:31:58 UTC  CROP  X01 X01_c01.jpg scan_box=423,357,512,401 size=700x346 on=G01
2026-12-03 19:31:58 UTC  CROP  X02 X02_c01.jpg scan_box=259,754,414,862 size=700x488 on=G02
2026-12-03 19:33:19 UTC  APPLY  places=14 changed=9 page_sha256=f0beb2c3dca3dcedcfb3edfcd3a59d21c3e21332ad7bb30b992358df75e5ca76 answers_sha256=ac6364a4a17e3a68f9603473ef3af41743ed23a4287d468b39500eb223a512fa unknown_commands=0
2026-12-03 19:33:20 UTC  DONE  all conditions hold
```
