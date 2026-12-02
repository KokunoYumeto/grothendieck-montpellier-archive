# How the run worked: Q1_36_1_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_36_1_004

Page: cote 1, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 11 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 29 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 10 |
| PLAIN | 1 |
| SENSE | 4 |
| SKELETON | 6 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 24 |
| low | 1 |
| medium | 12 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 26 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:06:20 UTC  PLACES  places=37 pictures=5 his=11 placed_by_map=49
2026-12-02 09:07:50 UTC  CROP  P03 P03_c01.jpg scan_box=1399,57,1705,128 size=700x162
2026-12-02 09:07:51 UTC  CROP  P05 P05_c01.jpg scan_box=222,213,421,290 size=700x271
2026-12-02 09:07:51 UTC  CROP  P08 P08_c01.jpg scan_box=871,278,997,337 size=700x328
2026-12-02 09:07:51 UTC  CROP  P09 P09_c01.jpg scan_box=491,398,854,461 size=700x121
2026-12-02 09:07:51 UTC  CROP  P10 P10_c01.jpg scan_box=1500,391,1716,460 size=700x224 on=G02
2026-12-02 09:07:51 UTC  CROP  P11 P11_c01.jpg scan_box=243,428,402,531 size=700x453
2026-12-02 09:07:51 UTC  CROP  P12 P12_c01.jpg scan_box=235,474,672,571 size=700x155
2026-12-02 09:07:52 UTC  CROP  P14 P14_c01.jpg scan_box=849,587,1060,641 size=700x179
2026-12-02 09:07:52 UTC  CROP  P15 P15_c01.jpg scan_box=1149,581,1343,637 size=700x202
2026-12-02 09:07:52 UTC  CROP  P16 P16_c01.jpg scan_box=1239,537,1715,614 size=700x113
2026-12-02 09:07:52 UTC  CROP  P17 P17_c01.jpg scan_box=768,628,830,696 size=638x700
2026-12-02 09:07:52 UTC  CROP  P18 P18_c01.jpg scan_box=1171,680,1252,727 size=700x406
2026-12-02 09:07:52 UTC  CROP  P20 P20_c01.jpg scan_box=256,765,486,817 size=700x158
2026-12-02 09:07:52 UTC  CROP  P22 P22_c01.jpg scan_box=998,947,1262,1020 size=700x194
2026-12-02 09:07:53 UTC  CROP  P23 P23_c01.jpg scan_box=1271,939,1334,1002 size=700x700
2026-12-02 09:07:53 UTC  CROP  P25 P25_c01.jpg scan_box=1535,1040,1595,1090 size=700x583
2026-12-02 09:07:53 UTC  CROP  P28 P28_c01.jpg scan_box=410,1232,456,1305 size=441x700
2026-12-02 09:07:53 UTC  CROP  P29 P29_c01.jpg scan_box=832,1225,1015,1280 size=700x210
2026-12-02 09:07:53 UTC  CROP  P30 P30_c01.jpg scan_box=1287,1224,1690,1287 size=700x109
2026-12-02 09:07:53 UTC  CROP  P37 P37_c01.jpg scan_box=347,1595,517,1656 size=700x251
2026-12-02 09:07:53 UTC  CROP  P38 P38_c01.jpg scan_box=955,1589,1026,1653 size=700x631
2026-12-02 09:07:54 UTC  CROP  P39 P39_c01.jpg scan_box=355,1708,512,1782 size=700x330
2026-12-02 09:07:54 UTC  CROP  P40 P40_c01.jpg scan_box=663,1700,770,1783 size=700x543
2026-12-02 09:07:54 UTC  CROP  P43 P43_c01.jpg scan_box=741,1784,977,1867 size=700x246
2026-12-02 09:07:54 UTC  CROP  P44 P44_c01.jpg scan_box=1421,1797,1497,1841 size=700x405
2026-12-02 09:07:54 UTC  CROP  P45 P45_c01.jpg scan_box=376,1905,495,1978 size=700x429
2026-12-02 09:07:54 UTC  CROP  P46 P46_c01.jpg scan_box=1457,1895,1712,1977 size=700x225
2026-12-02 09:07:55 UTC  CROP  P47 P47_c01.jpg scan_box=390,1992,572,2059 size=700x258
2026-12-02 09:07:55 UTC  CROP  P48 P48_c01.jpg scan_box=377,2097,608,2164 size=700x203
2026-12-02 09:09:03 UTC  CROP  P12 P12_c02.jpg scan_box=763,476,1133,552 size=700x144
2026-12-02 09:09:03 UTC  CROP  P16 P16_c02.jpg scan_box=1598,534,1713,611 size=700x469
2026-12-02 09:09:04 UTC  CROP  P46 P46_c02.jpg scan_box=1659,1898,1716,1983 size=469x700 on=G05
2026-12-02 09:09:04 UTC  CROP  P06 P06_c01.jpg scan_box=668,196,901,272 size=700x228
2026-12-02 09:09:04 UTC  CROP  P32 P32_c01.jpg scan_box=535,1372,671,1430 size=700x299
2026-12-02 09:09:04 UTC  CROP  P34 P34_c01.jpg scan_box=580,1365,917,1429 size=700x133
2026-12-02 09:09:04 UTC  CROP  P04 P04_c01.jpg scan_box=1043,132,1311,201 size=700x180
2026-12-02 09:10:08 UTC  READINGS  places=37 letters=74 seen_sha256=753d24f39f7da273a13c55f964599bc89622b558b75e58c427e555905c865d23
2026-12-02 09:10:49 UTC  CROP  X01 X01_c01.jpg scan_box=933,203,1298,277 size=700x142 on=G01
2026-12-02 09:10:49 UTC  CROP  P06 P06_c02.jpg scan_box=673,207,885,263 size=700x185
2026-12-02 09:10:49 UTC  CROP  P37 P37_c02.jpg scan_box=1471,1506,1656,1582 size=700x288
2026-12-02 09:13:52 UTC  APPLY  places=37 changed=8 page_sha256=a17f4c596a093b1d1da87fa50b5c2ff0768acb1cb250610338b35e7d5be7c07a answers_sha256=529e37b090016fef39ced176c38bc1618aaabc4d07a450f17cc1943e0b44e139 unknown_commands=0
2026-12-02 09:13:52 UTC  DONE  all conditions hold
2026-12-02 09:34:19 UTC  DONE  all conditions hold
```
