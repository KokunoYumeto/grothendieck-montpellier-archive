# How the run worked: Q137_08_137_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_08_137_034

Page: cote 137, scan 34. Written by tools/done.py from out/progress.log, 2026-12-03 14:28:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:22:13 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=22
2026-12-03 14:23:18 UTC  CROP  P01 P01_c01.jpg scan_box=254,51,586,133 size=700x173 on=page.jpg
2026-12-03 14:23:18 UTC  CROP  P02 P02_c01.jpg scan_box=1168,51,1504,133 size=700x171 on=page.jpg
2026-12-03 14:23:18 UTC  CROP  P03 P03_c01.jpg scan_box=759,322,904,406 size=700x406 on=G01
2026-12-03 14:23:18 UTC  CROP  P04 P04_c01.jpg scan_box=311,417,388,481 size=700x582
2026-12-03 14:23:18 UTC  CROP  P05 P05_c01.jpg scan_box=1282,417,1391,467 size=700x321
2026-12-03 14:23:19 UTC  CROP  P06 P06_c01.jpg scan_box=578,487,680,554 size=700x460
2026-12-03 14:23:19 UTC  CROP  P07 P07_c01.jpg scan_box=332,584,433,685 size=700x700
2026-12-03 14:23:19 UTC  CROP  P09 P09_c01.jpg scan_box=925,604,1028,659 size=700x374
2026-12-03 14:23:19 UTC  CROP  P10 P10_c01.jpg scan_box=456,691,860,792 size=700x175
2026-12-03 14:23:19 UTC  CROP  P11 P11_c01.jpg scan_box=701,798,1060,884 size=700x168
2026-12-03 14:23:19 UTC  CROP  P12 P12_c01.jpg scan_box=1264,900,1469,968 size=700x232 on=G02
2026-12-03 14:23:19 UTC  CROP  P13 P13_c01.jpg scan_box=487,1123,911,1223 size=700x165
2026-12-03 14:23:20 UTC  CROP  P13 P13_c02.jpg scan_box=917,1112,1415,1202 size=700x127
2026-12-03 14:23:20 UTC  CROP  P14 P14_c01.jpg scan_box=835,1229,1460,1308 size=700x88
2026-12-03 14:23:20 UTC  CROP  P14 P14_c02.jpg scan_box=704,1314,1102,1391 size=700x135
2026-12-03 14:23:20 UTC  CROP  P15 P15_c01.jpg scan_box=1142,1382,1237,1459 size=700x567 on=G03
2026-12-03 14:23:20 UTC  CROP  P16 P16_c01.jpg scan_box=396,1551,484,1624 size=700x581
2026-12-03 14:23:20 UTC  CROP  P18 P18_c01.jpg scan_box=479,1730,719,1834 size=700x303
2026-12-03 14:23:21 UTC  CROP  P18 P18_c02.jpg scan_box=1006,1754,1276,1863 size=700x283
2026-12-03 14:23:21 UTC  CROP  P19 P19_c01.jpg scan_box=494,1862,760,1938 size=700x200
2026-12-03 14:23:21 UTC  CROP  P20 P20_c01.jpg scan_box=561,1929,924,2016 size=700x168
2026-12-03 14:23:21 UTC  CROP  P20 P20_c02.jpg scan_box=930,1938,1386,2022 size=700x129
2026-12-03 14:23:21 UTC  CROP  P21 P21_c01.jpg scan_box=921,2011,1186,2098 size=700x230
2026-12-03 14:23:21 UTC  CROP  P22 P22_c01.jpg scan_box=1018,2113,1199,2173 size=700x232
2026-12-03 14:25:11 UTC  CROP  P04 P04_c02.jpg scan_box=1253,332,1386,402 size=700x368 on=G01
2026-12-03 14:25:11 UTC  READINGS  places=20 letters=37 seen_sha256=5dfa6be8717f4cbff32ca878b1d9fcba2dd21fe4a17701ef7eed13f53f2b4b47
2026-12-03 14:28:04 UTC  APPLY  places=20 changed=12 page_sha256=b22f178a925fb9f77d8570a5bdd65947efd96cf372899285d69dc5223f163cb4 answers_sha256=d2fc275e6d42c130649ea5a8c9374e9987b843a4999c7cefccb86e7edefb660e unknown_commands=0
2026-12-03 14:28:04 UTC  DONE  all conditions hold
```
