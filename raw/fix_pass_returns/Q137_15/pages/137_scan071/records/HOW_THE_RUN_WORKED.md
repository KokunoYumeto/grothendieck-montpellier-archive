# How the run worked: Q137_15_137_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_15_137_071

Page: cote 137, scan 71. Written by tools/done.py from out/progress.log, 2026-12-03 14:57:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:50:39 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=18
2026-12-03 14:51:53 UTC  CROP  P03 P03_c01.jpg scan_box=441,190,812,277 size=700x164
2026-12-03 14:51:53 UTC  CROP  P04 P04_c01.jpg scan_box=533,292,773,350 size=700x169
2026-12-03 14:51:53 UTC  CROP  P06 P06_c01.jpg scan_box=735,604,917,704 size=700x385
2026-12-03 14:51:53 UTC  CROP  P07 P07_c01.jpg scan_box=318,915,622,1017 size=700x235
2026-12-03 14:51:54 UTC  CROP  P08 P08_c01.jpg scan_box=324,1015,530,1119 size=700x353
2026-12-03 14:51:54 UTC  CROP  P09 P09_c01.jpg scan_box=662,1300,1111,1406 size=700x165
2026-12-03 14:51:54 UTC  CROP  P10 P10_c01.jpg scan_box=747,1475,1067,1583 size=700x236
2026-12-03 14:51:54 UTC  CROP  P11 P11_c01.jpg scan_box=392,1719,790,1830 size=700x195
2026-12-03 14:51:54 UTC  CROP  P12 P12_c01.jpg scan_box=354,1810,752,1932 size=700x215
2026-12-03 14:51:55 UTC  CROP  P13 P13_c01.jpg scan_box=473,1896,778,2014 size=700x271
2026-12-03 14:51:55 UTC  CROP  P13 P13_c02.jpg scan_box=867,1873,1382,1979 size=700x144
2026-12-03 14:51:55 UTC  CROP  P14 P14_c01.jpg scan_box=362,1989,746,2094 size=700x191
2026-12-03 14:51:55 UTC  CROP  P15 P15_c01.jpg scan_box=700,2040,1177,2138 size=700x144
2026-12-03 14:51:55 UTC  CROP  P16 P16_c01.jpg scan_box=860,2107,1149,2189 size=700x199
2026-12-03 14:51:55 UTC  CROP  P18 P18_c01.jpg scan_box=852,2169,1371,2225 size=700x76
2026-12-03 14:51:56 UTC  CROP  P19 P19_c01.jpg scan_box=44,1637,350,2098 size=465x700
2026-12-03 14:51:56 UTC  CROP  P19 P19_c02.jpg scan_box=33,1225,357,1675 size=504x700
2026-12-03 14:51:56 UTC  CROP  P19 P19_c03.jpg scan_box=29,854,357,1263 size=561x700
2026-12-03 14:51:56 UTC  CROP  X01 X01_c01.jpg scan_box=709,553,1108,658 size=700x184 on=G02
2026-12-03 14:53:16 UTC  CROP  P10 P10_c02.jpg scan_box=1058,1463,1177,1562 size=700x582
2026-12-03 14:53:16 UTC  CROP  X02 X02_c01.jpg scan_box=1237,2076,1387,2156 size=700x373 on=G04
2026-12-03 14:54:40 UTC  READINGS  places=17 letters=33 seen_sha256=56ec664113bdc2036a453246159e4418dffd0d67152e64e0fadbad3a6d05cfb8
2026-12-03 14:57:35 UTC  APPLY  places=17 changed=12 page_sha256=9eb5b0f5e461f3c8bbb5bd23a36911263beb21dd4460b6022830e3aef0eefa07 answers_sha256=8927607d8f4ec26e28d8ce18304e25f69fc3bf4993bcef2ada6b80c3eecf2e6b unknown_commands=0
2026-12-03 14:57:35 UTC  DONE  all conditions hold
```
