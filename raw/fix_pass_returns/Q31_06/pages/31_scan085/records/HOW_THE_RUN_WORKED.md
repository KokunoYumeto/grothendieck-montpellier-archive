# How the run worked: Q31_06_31_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_06_31_085

Page: cote 31, scan 85. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 20 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:42:24 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=23
2026-12-02 12:44:14 UTC  CROP  P01 P01_c01.jpg scan_box=321,199,446,280 size=700x454
2026-12-02 12:44:14 UTC  CROP  P02 P02_c01.jpg scan_box=1210,199,1415,289 size=700x307
2026-12-02 12:44:14 UTC  CROP  P03 P03_c01.jpg scan_box=1417,205,1500,281 size=700x641
2026-12-02 12:44:14 UTC  CROP  P04 P04_c01.jpg scan_box=332,284,736,382 size=700x170
2026-12-02 12:44:15 UTC  CROP  P05 P05_c01.jpg scan_box=149,419,233,533 size=516x700
2026-12-02 12:44:15 UTC  CROP  P06 P06_c01.jpg scan_box=378,417,505,516 size=700x546
2026-12-02 12:44:15 UTC  CROP  P08 P08_c01.jpg scan_box=147,667,245,765 size=700x700
2026-12-02 12:44:15 UTC  CROP  P09 P09_c01.jpg scan_box=409,660,535,763 size=700x572
2026-12-02 12:44:15 UTC  CROP  P10 P10_c01.jpg scan_box=1301,658,1567,746 size=700x232
2026-12-02 12:44:16 UTC  CROP  P11 P11_c01.jpg scan_box=1138,771,1467,865 size=700x200
2026-12-02 12:44:16 UTC  CROP  P12 P12_c01.jpg scan_box=795,945,925,1029 size=700x452
2026-12-02 12:44:16 UTC  CROP  P13 P13_c01.jpg scan_box=587,1028,966,1184 size=700x288
2026-12-02 12:44:16 UTC  CROP  P13 P13_c02.jpg scan_box=966,1019,1158,1123 size=700x379
2026-12-02 12:44:16 UTC  CROP  P14 P14_c01.jpg scan_box=643,1229,772,1324 size=700x516
2026-12-02 12:44:16 UTC  CROP  P14 P14_c02.jpg scan_box=1048,1207,1439,1323 size=700x208
2026-12-02 12:44:17 UTC  CROP  P15 P15_c01.jpg scan_box=1320,1295,1631,1481 size=700x419
2026-12-02 12:44:17 UTC  CROP  P15 P15_c02.jpg scan_box=325,1631,1062,1751 size=700x114
2026-12-02 12:44:17 UTC  CROP  P16 P16_c01.jpg scan_box=1141,1592,1633,1810 size=700x310
2026-12-02 12:44:17 UTC  CROP  P17 P17_c01.jpg scan_box=1403,1686,1627,1803 size=700x366
2026-12-02 12:44:17 UTC  CROP  P19 P19_c01.jpg scan_box=762,1883,992,1996 size=700x344
2026-12-02 12:44:18 UTC  CROP  P19 P19_c02.jpg scan_box=1169,1878,1533,1979 size=700x194
2026-12-02 12:44:18 UTC  CROP  P20 P20_c01.jpg scan_box=144,2020,246,2130 size=649x700
2026-12-02 12:44:18 UTC  CROP  P21 P21_c01.jpg scan_box=1308,1984,1620,2066 size=700x184
2026-12-02 12:44:18 UTC  CROP  P22 P22_c01.jpg scan_box=716,2045,1060,2105 size=700x122
2026-12-02 12:44:18 UTC  CROP  P23 P23_c01.jpg scan_box=730,2073,1035,2149 size=700x174
2026-12-02 12:44:19 UTC  CROP  P23 P23_c02.jpg scan_box=1037,2066,1386,2147 size=700x162
2026-12-02 12:44:19 UTC  CROP  P24 P24_c01.jpg scan_box=1297,504,1669,692 size=700x354
2026-12-02 12:44:19 UTC  CROP  P25 P25_c01.jpg scan_box=23,1635,358,1998 size=646x700 on=G05
2026-12-02 12:44:19 UTC  CROP  P26 P26_c01.jpg scan_box=1395,1297,1643,1453 size=700x440 on=G04
2026-12-02 12:46:15 UTC  CROP  X01 X01_c01.jpg scan_box=963,539,1083,619 size=700x467 on=G01
2026-12-02 12:47:50 UTC  READINGS  places=24 letters=46 seen_sha256=e71a8086901b7523d907a988b7215e03c3e8b5b58363e31dd7616a41a4c45d43
2026-12-02 12:49:36 UTC  CROP  P24 P24_c02.jpg scan_box=173,261,214,315 size=531x700 on=G01
2026-12-02 12:49:36 UTC  CROP  P18 P18_c01.jpg scan_box=913,1803,1055,1892 size=700x439 on=G05
2026-12-02 12:53:04 UTC  APPLY  places=24 changed=12 page_sha256=17fcc6be3e2138851f4e402e9fe29df266fa26fcd4c73302355581c092249183 answers_sha256=20a8cfb0b973877ca7825392611391419197fc1bf36f27c8791976818b173ccf unknown_commands=0
2026-12-02 12:53:04 UTC  DONE  all conditions hold
2026-12-02 13:03:30 UTC  DONE  all conditions hold
```
