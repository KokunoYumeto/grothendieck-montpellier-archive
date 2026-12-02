# How the run worked: Q91_13_91_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_13_91_091

Page: cote 91, scan 91. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 9 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 29 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:07:22 UTC  PLACES  places=33 pictures=6 his=0 placed_by_map=41
2026-12-02 09:09:17 UTC  CROP  P02 P02_c01.jpg scan_box=698,48,848,129 size=700x378
2026-12-02 09:09:17 UTC  CROP  P03 P03_c01.jpg scan_box=878,58,1142,130 size=700x191
2026-12-02 09:09:17 UTC  CROP  P07 P07_c01.jpg scan_box=478,435,579,514 size=700x548
2026-12-02 09:09:17 UTC  CROP  P08 P08_c01.jpg scan_box=572,426,817,517 size=700x260
2026-12-02 09:09:18 UTC  CROP  P09 P09_c01.jpg scan_box=1227,425,1389,515 size=700x389
2026-12-02 09:09:18 UTC  CROP  P10 P10_c01.jpg scan_box=504,522,706,624 size=700x353
2026-12-02 09:09:18 UTC  CROP  P11 P11_c01.jpg scan_box=446,621,830,711 size=700x164 on=G02
2026-12-02 09:09:18 UTC  CROP  P13 P13_c01.jpg scan_box=1421,695,1576,761 size=700x298
2026-12-02 09:09:18 UTC  CROP  P14 P14_c01.jpg scan_box=948,755,1148,828 size=700x256
2026-12-02 09:09:19 UTC  CROP  P15 P15_c01.jpg scan_box=1082,788,1276,846 size=700x209
2026-12-02 09:09:19 UTC  CROP  P16 P16_c01.jpg scan_box=1348,863,1562,934 size=700x232
2026-12-02 09:09:19 UTC  CROP  P17 P17_c01.jpg scan_box=683,968,928,1037 size=700x197
2026-12-02 09:09:19 UTC  CROP  P18 P18_c01.jpg scan_box=647,1076,903,1143 size=700x183 on=G03
2026-12-02 09:09:19 UTC  CROP  P19 P19_c01.jpg scan_box=756,1013,1139,1106 size=700x170
2026-12-02 09:09:19 UTC  CROP  P20 P20_c01.jpg scan_box=308,1251,789,1328 size=700x112 on=G04
2026-12-02 09:09:20 UTC  CROP  P22 P22_c01.jpg scan_box=389,1496,962,1574 size=700x95
2026-12-02 09:09:20 UTC  CROP  P23 P23_c01.jpg scan_box=357,1573,511,1628 size=700x250 on=G05
2026-12-02 09:09:20 UTC  CROP  P24 P24_c01.jpg scan_box=893,1568,1015,1629 size=700x350 on=G05
2026-12-02 09:09:20 UTC  CROP  P25 P25_c01.jpg scan_box=1376,1561,1561,1621 size=700x227 on=G05
2026-12-02 09:09:20 UTC  CROP  P26 P26_c01.jpg scan_box=572,1627,699,1689 size=700x342 on=G05
2026-12-02 09:09:20 UTC  CROP  P27 P27_c01.jpg scan_box=887,1622,1215,1688 size=700x141 on=G05
2026-12-02 09:09:21 UTC  CROP  P29 P29_c01.jpg scan_box=1458,1625,1541,1683 size=700x489 on=G05
2026-12-02 09:09:21 UTC  CROP  P30 P30_c01.jpg scan_box=338,1697,514,1781 size=700x334 on=G05
2026-12-02 09:09:21 UTC  CROP  P31 P31_c01.jpg scan_box=714,1673,940,1738 size=700x201 on=G05
2026-12-02 09:09:21 UTC  CROP  P32 P32_c01.jpg scan_box=974,1677,1084,1744 size=700x426 on=G05
2026-12-02 09:09:21 UTC  CROP  P33 P33_c01.jpg scan_box=602,1729,1042,1803 size=700x118
2026-12-02 09:09:21 UTC  CROP  P37 P37_c01.jpg scan_box=939,1979,1099,2045 size=700x289
2026-12-02 09:09:21 UTC  CROP  P38 P38_c01.jpg scan_box=1097,1978,1181,2033 size=700x458
2026-12-02 09:09:22 UTC  CROP  P40 P40_c01.jpg scan_box=460,2074,672,2131 size=700x188
2026-12-02 09:09:22 UTC  CROP  P41 P41_c01.jpg scan_box=1163,2069,1283,2130 size=700x356
2026-12-02 09:09:22 UTC  CROP  P42 P42_c01.jpg scan_box=100,164,286,328 size=700x617 on=G01
2026-12-02 09:09:22 UTC  CROP  P43 P43_c01.jpg scan_box=63,933,290,1054 size=700x373 on=G03
2026-12-02 09:09:22 UTC  CROP  P44 P44_c01.jpg scan_box=88,1965,296,2136 size=700x575 on=G06
2026-12-02 09:10:47 UTC  READINGS  places=33 letters=66 seen_sha256=cdc02256c8f93cc771c8d49f1f4587eb9a1a1ef057abc5b98283d2399e8f1437
2026-12-02 09:12:32 UTC  CROP  X01 X01_c01.jpg scan_box=998,948,1536,1021 size=700x95 on=G03
2026-12-02 09:12:33 UTC  CROP  X02 X02_c01.jpg scan_box=922,701,1032,775 size=700x471 on=G02
2026-12-02 09:14:28 UTC  APPLY  places=33 changed=15 page_sha256=a7126f7a0d39c73026c84aaa47246e6d79a3059735159877e42c692e88fee4af answers_sha256=53eaa20c2e3ee2692399ec2f2e4755681e207e94107d777a22983ed5e02291fd unknown_commands=0
2026-12-02 09:14:28 UTC  DONE  all conditions hold
2026-12-02 09:40:28 UTC  DONE  all conditions hold
```
