# How the run worked: Q93_34_93_221

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_34_93_221

Page: cote 93, scan 221. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:24:50 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=16
2026-12-02 12:26:08 UTC  CROP  P02 P02_c01.jpg scan_box=1470,35,1734,114 size=700x209
2026-12-02 12:26:09 UTC  CROP  P03 P03_c01.jpg scan_box=1030,124,1159,245 size=700x657
2026-12-02 12:26:09 UTC  CROP  P03 P03_c02.jpg scan_box=548,141,759,245 size=700x345
2026-12-02 12:26:09 UTC  CROP  P04 P04_c01.jpg scan_box=580,643,875,777 size=700x318
2026-12-02 12:26:09 UTC  CROP  P07 P07_c01.jpg scan_box=291,912,980,1026 size=700x116
2026-12-02 12:26:10 UTC  CROP  P08 P08_c01.jpg scan_box=468,1072,634,1186 size=700x481
2026-12-02 12:26:10 UTC  CROP  P11 P11_c01.jpg scan_box=1017,1488,1325,1606 size=700x268
2026-12-02 12:26:10 UTC  CROP  P12 P12_c01.jpg scan_box=1438,1487,1704,1589 size=700x268
2026-12-02 12:26:11 UTC  CROP  P14 P14_c01.jpg scan_box=812,1675,908,1746 size=700x518
2026-12-02 12:26:11 UTC  CROP  P15 P15_c01.jpg scan_box=1499,1635,1731,1737 size=700x308
2026-12-02 12:26:11 UTC  CROP  P16 P16_c01.jpg scan_box=724,1864,916,1956 size=700x335
2026-12-02 12:26:11 UTC  CROP  P16 P16_c02.jpg scan_box=1152,1919,1255,2029 size=655x700
2026-12-02 12:26:12 UTC  CROP  P17 P17_c01.jpg scan_box=32,704,255,939 size=664x700 on=page.jpg
2026-12-02 12:26:12 UTC  CROP  X01 X01_c01.jpg scan_box=536,1509,863,1655 size=700x313 on=G03
2026-12-02 12:27:37 UTC  READINGS  places=12 letters=21 seen_sha256=2c16ecc8d77920edb16e1ea98ecfe9a19a23b4610572a761cb44afeb4b36957a
2026-12-02 12:28:31 UTC  CROP  P17 P17_c02.jpg scan_box=222,242,553,488 size=700x520 on=G01
2026-12-02 12:28:31 UTC  CROP  P18 P18_c01.jpg scan_box=39,691,255,926 size=643x700 on=G02
2026-12-02 12:28:32 UTC  CROP  P16 P16_c03.jpg scan_box=857,2024,1141,2210 size=700x458
2026-12-02 12:30:44 UTC  APPLY  places=12 changed=10 page_sha256=e08c905381e52419441ba1f7db681a5b9ea1896ee3288a3e24b308777d646875 answers_sha256=a980d8f7cf9f013315e06b79c0de525230947a88f1b827c1018d542527466ab2 unknown_commands=0
2026-12-02 12:30:44 UTC  DONE  all conditions hold
2026-12-02 13:01:23 UTC  DONE  all conditions hold
```
