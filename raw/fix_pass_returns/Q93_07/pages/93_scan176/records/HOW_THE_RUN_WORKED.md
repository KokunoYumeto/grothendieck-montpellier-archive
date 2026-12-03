# How the run worked: Q93_07_93_176

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_07_93_176

Page: cote 93, scan 176. Written by tools/done.py from out/progress.log, 2026-12-03 09:07:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:48:16 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=16
2026-12-03 08:49:48 UTC  CROP  P01 P01_c01.jpg scan_box=516,111,990,251 size=700x207
2026-12-03 08:49:48 UTC  CROP  P01 P01_c02.jpg scan_box=1070,106,1382,203 size=700x218
2026-12-03 08:49:48 UTC  CROP  P02 P02_c01.jpg scan_box=655,344,978,439 size=700x206
2026-12-03 08:49:49 UTC  CROP  P03 P03_c01.jpg scan_box=683,436,811,541 size=700x574
2026-12-03 08:49:49 UTC  CROP  P04 P04_c01.jpg scan_box=800,453,966,532 size=700x333
2026-12-03 08:49:49 UTC  CROP  P05 P05_c01.jpg scan_box=975,458,1231,520 size=700x170
2026-12-03 08:49:49 UTC  CROP  P07 P07_c01.jpg scan_box=1038,588,1199,669 size=700x352
2026-12-03 08:49:49 UTC  CROP  P08 P08_c01.jpg scan_box=664,748,1226,878 size=700x162
2026-12-03 08:49:49 UTC  CROP  P08 P08_c02.jpg scan_box=1358,714,1660,918 size=700x473
2026-12-03 08:49:50 UTC  CROP  P09 P09_c01.jpg scan_box=528,943,1009,1079 size=700x198
2026-12-03 08:49:50 UTC  CROP  P10 P10_c01.jpg scan_box=1401,1042,1665,1116 size=700x196
2026-12-03 08:49:50 UTC  CROP  P12 P12_c01.jpg scan_box=541,1487,785,1593 size=700x304
2026-12-03 08:49:50 UTC  CROP  P12 P12_c02.jpg scan_box=836,1470,1441,1569 size=700x115
2026-12-03 08:49:50 UTC  CROP  P13 P13_c01.jpg scan_box=1404,1769,1541,1841 size=700x368
2026-12-03 08:49:50 UTC  CROP  P14 P14_c01.jpg scan_box=632,2043,715,2101 size=700x489
2026-12-03 08:49:50 UTC  CROP  P15 P15_c01.jpg scan_box=951,2010,1177,2089 size=700x245
2026-12-03 08:49:51 UTC  CROP  P16 P16_c01.jpg scan_box=1202,2008,1555,2107 size=700x196
2026-12-03 08:49:51 UTC  CROP  P17 P17_c01.jpg scan_box=52,1182,277,1403 size=700x688 on=M01
2026-12-03 08:51:15 UTC  READINGS  places=15 letters=29 seen_sha256=17c9f8eec3fad2a01fdfef59492e8e4166317cfb523f6027b76610e11d328674
2026-12-03 08:52:22 UTC  CROP  P17 P17_c02.jpg scan_box=1372,755,1582,918 size=700x543 on=G02
2026-12-03 08:52:22 UTC  CROP  X01 X01_c01.jpg scan_box=1062,1951,1552,2021 size=700x100 on=G04
2026-12-03 08:53:47 UTC  APPLY  places=15 changed=5 page_sha256=da75a8da18bd135af87d909f86ed576aefa87c9704c617a990497c2371960922 answers_sha256=892fe89acf66cb65ff2ed341852315dacb7ff9ae02ccf19df61e6eebb700787e unknown_commands=0
2026-12-03 08:53:47 UTC  DONE  all conditions hold
2026-12-03 09:07:08 UTC  DONE  all conditions hold
```
