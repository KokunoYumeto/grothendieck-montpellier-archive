# How the run worked: Q158_07_158_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_07_158_040

Page: cote 158, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 09:17:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 21 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:02:10 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=35
2026-12-02 09:03:57 UTC  CROP  P01 P01_c01.jpg scan_box=227,74,548,185 size=700x242
2026-12-02 09:03:57 UTC  CROP  P03 P03_c01.jpg scan_box=887,246,1349,358 size=700x170
2026-12-02 09:03:58 UTC  CROP  P05 P05_c01.jpg scan_box=639,359,795,443 size=700x377
2026-12-02 09:03:58 UTC  CROP  P07 P07_c01.jpg scan_box=1069,436,1321,523 size=700x242
2026-12-02 09:03:58 UTC  CROP  P08 P08_c01.jpg scan_box=414,574,771,658 size=700x165
2026-12-02 09:03:58 UTC  CROP  P09 P09_c01.jpg scan_box=845,562,1012,638 size=700x319
2026-12-02 09:03:58 UTC  CROP  P10 P10_c01.jpg scan_box=697,741,878,783 size=700x162
2026-12-02 09:03:59 UTC  CROP  P11 P11_c01.jpg scan_box=728,774,936,903 size=700x434
2026-12-02 09:03:59 UTC  CROP  P12 P12_c01.jpg scan_box=1240,863,1332,964 size=638x700
2026-12-02 09:03:59 UTC  CROP  P13 P13_c01.jpg scan_box=1384,882,1508,961 size=700x446
2026-12-02 09:03:59 UTC  CROP  P14 P14_c01.jpg scan_box=747,986,929,1062 size=700x292
2026-12-02 09:03:59 UTC  CROP  P16 P16_c01.jpg scan_box=528,1082,686,1173 size=700x403
2026-12-02 09:04:00 UTC  CROP  P17 P17_c01.jpg scan_box=931,1059,1178,1164 size=700x298
2026-12-02 09:04:00 UTC  CROP  P18 P18_c01.jpg scan_box=1166,1051,1476,1150 size=700x224
2026-12-02 09:04:00 UTC  CROP  P19 P19_c01.jpg scan_box=1183,1144,1450,1245 size=700x265
2026-12-02 09:04:00 UTC  CROP  P20 P20_c01.jpg scan_box=287,1285,436,1397 size=700x526
2026-12-02 09:04:00 UTC  CROP  P22 P22_c01.jpg scan_box=284,1385,492,1469 size=700x283
2026-12-02 09:04:00 UTC  CROP  P23 P23_c01.jpg scan_box=937,1415,1034,1481 size=700x476
2026-12-02 09:04:01 UTC  CROP  P25 P25_c01.jpg scan_box=955,1489,1094,1579 size=700x453
2026-12-02 09:04:01 UTC  CROP  P26 P26_c01.jpg scan_box=356,1706,544,1796 size=700x335
2026-12-02 09:04:01 UTC  CROP  P27 P27_c01.jpg scan_box=652,1682,977,1776 size=700x202
2026-12-02 09:04:01 UTC  CROP  P29 P29_c01.jpg scan_box=769,1911,880,2011 size=700x631
2026-12-02 09:04:01 UTC  CROP  P30 P30_c01.jpg scan_box=1153,1910,1254,2017 size=661x700
2026-12-02 09:04:01 UTC  CROP  P32 P32_c01.jpg scan_box=862,2057,1154,2169 size=700x268 on=G05
2026-12-02 09:04:02 UTC  CROP  P33 P33_c01.jpg scan_box=284,2194,646,2275 size=700x157
2026-12-02 09:04:02 UTC  CROP  P34 P34_c01.jpg scan_box=1038,2139,1461,2224 size=700x141
2026-12-02 09:04:02 UTC  CROP  P35 P35_c01.jpg scan_box=905,2245,997,2304 size=700x449
2026-12-02 09:05:54 UTC  CROP  P08 P08_c02.jpg scan_box=426,581,575,650 size=700x324
2026-12-02 09:05:55 UTC  CROP  P18 P18_c02.jpg scan_box=1356,1057,1468,1133 size=700x475
2026-12-02 09:05:55 UTC  CROP  P33 P33_c02.jpg scan_box=528,2201,661,2252 size=700x268
2026-12-02 09:07:31 UTC  READINGS  places=27 letters=53 seen_sha256=94017110205ebe20ab7f2db2771756f2eb21899d3aaab2986efcb43a4e942cfc
2026-12-02 09:10:08 UTC  CROP  X01 X01_c01.jpg scan_box=594,2194,663,2253 size=700x599 on=G05
2026-12-02 09:12:05 UTC  APPLY  places=27 changed=7 page_sha256=995ebc2a1150ee96283531237b9805b212c80a543262e379db6558463f3a7d6e answers_sha256=3cdf1df078a6f50c99a3364ed48334111fd0059f8616710f4f23d73d8169d5ee unknown_commands=0
2026-12-02 09:12:05 UTC  DONE  all conditions hold
2026-12-02 09:17:28 UTC  DONE  all conditions hold
```
