# How the run worked: Q46_14_46_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_14_46_045

Page: cote 46, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 20:48:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 11 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:44:17 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=24
2026-12-03 20:44:27 UTC  CROP  P01 P01_c01.jpg scan_box=226,92,432,200 size=700x367
2026-12-03 20:44:27 UTC  CROP  P02 P02_c01.jpg scan_box=554,97,843,197 size=700x242
2026-12-03 20:44:27 UTC  CROP  P03 P03_c01.jpg scan_box=869,72,1101,182 size=700x332
2026-12-03 20:44:27 UTC  CROP  P04 P04_c01.jpg scan_box=1175,168,1640,257 size=700x134
2026-12-03 20:44:28 UTC  CROP  P05 P05_c01.jpg scan_box=1330,232,1415,308 size=700x626
2026-12-03 20:44:28 UTC  CROP  P06 P06_c01.jpg scan_box=291,293,545,367 size=700x204
2026-12-03 20:44:28 UTC  CROP  P07 P07_c01.jpg scan_box=314,342,454,429 size=700x435
2026-12-03 20:44:28 UTC  CROP  P08 P08_c01.jpg scan_box=768,311,902,415 size=700x543
2026-12-03 20:44:28 UTC  CROP  P09 P09_c01.jpg scan_box=1331,321,1557,416 size=700x294
2026-12-03 20:44:28 UTC  CROP  P11 P11_c01.jpg scan_box=488,399,1131,504 size=700x114 on=G01
2026-12-03 20:44:28 UTC  CROP  P13 P13_c01.jpg scan_box=605,516,995,594 size=700x140
2026-12-03 20:44:28 UTC  CROP  P14 P14_c01.jpg scan_box=338,746,957,877 size=700x148
2026-12-03 20:44:38 UTC  CROP  P15 P15_c01.jpg scan_box=920,864,1427,966 size=700x141
2026-12-03 20:44:38 UTC  CROP  P15 P15_c02.jpg scan_box=277,1050,1013,1157 size=700x102 on=page.jpg
2026-12-03 20:44:38 UTC  CROP  P16 P16_c01.jpg scan_box=339,1362,524,1453 size=700x344
2026-12-03 20:44:38 UTC  CROP  P17 P17_c01.jpg scan_box=515,1618,629,1710 size=700x565
2026-12-03 20:44:38 UTC  CROP  P18 P18_c01.jpg scan_box=816,1575,1002,1685 size=700x414
2026-12-03 20:44:39 UTC  CROP  P19 P19_c01.jpg scan_box=380,1740,526,1801 size=700x292
2026-12-03 20:44:39 UTC  CROP  P20 P20_c01.jpg scan_box=525,1900,862,2010 size=700x228
2026-12-03 20:44:39 UTC  CROP  P21 P21_c01.jpg scan_box=872,1906,1008,1986 size=700x412
2026-12-03 20:44:39 UTC  CROP  P24 P24_c01.jpg scan_box=1261,2044,1436,2116 size=700x288
2026-12-03 20:44:39 UTC  CROP  P25 P25_c01.jpg scan_box=40,1686,340,1896 size=700x490
2026-12-03 20:44:39 UTC  CROP  P25 P25_c02.jpg scan_box=36,1851,317,2051 size=700x498
2026-12-03 20:44:39 UTC  CROP  P26 P26_c01.jpg scan_box=79,1855,454,2120 size=700x495
2026-12-03 20:44:39 UTC  CROP  P26 P26_c02.jpg scan_box=22,1651,327,1884 size=700x535 on=page.jpg
2026-12-03 20:44:59 UTC  READINGS  places=22 letters=43 seen_sha256=4a738d2f1dec2dd73e1017944cbec6c7738e602df75b5c129eb5b4356e262333
2026-12-03 20:45:09 UTC  CROP  X01 X01_c01.jpg scan_box=865,307,1313,421 size=700x178 on=G01
2026-12-03 20:45:44 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 20:45:58 UTC  APPLY  places=22 changed=10 page_sha256=e4897e90bf19f5a67f96531755bdf64707e47714288cbd10de7c6ac89ee0e5f7 answers_sha256=9c6ae6059e7339c81ca97e5f658cc701d247b7e7ef53a7e27c2e2df5d3d34b79 unknown_commands=0
2026-12-03 20:45:58 UTC  DONE  all conditions hold
2026-12-03 20:48:09 UTC  DONE  all conditions hold
```
