# How the run worked: Q64_02_64_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_02_64_132

Page: cote 64, scan 132. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 7 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 6 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:33:25 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=25
2026-12-02 11:34:33 UTC  CROP  P01 P01_c01.jpg scan_box=539,123,999,192 size=700x105
2026-12-02 11:34:33 UTC  CROP  P02 P02_c01.jpg scan_box=284,133,804,291 size=700x213
2026-12-02 11:34:33 UTC  CROP  P03 P03_c01.jpg scan_box=645,354,1176,454 size=700x132 on=page.jpg
2026-12-02 11:34:33 UTC  CROP  P09 P09_c01.jpg scan_box=471,1055,607,1157 size=700x525
2026-12-02 11:34:33 UTC  CROP  P09 P09_c02.jpg scan_box=773,1052,902,1148 size=700x521
2026-12-02 11:34:33 UTC  CROP  P11 P11_c01.jpg scan_box=948,1204,1248,1285 size=700x189
2026-12-02 11:34:33 UTC  CROP  P14 P14_c01.jpg scan_box=225,1471,472,1572 size=700x286
2026-12-02 11:34:34 UTC  CROP  P15 P15_c01.jpg scan_box=479,1549,559,1642 size=602x700
2026-12-02 11:34:34 UTC  CROP  P15 P15_c02.jpg scan_box=809,1545,1359,1691 size=700x186
2026-12-02 11:34:34 UTC  CROP  P17 P17_c01.jpg scan_box=280,1731,581,1930 size=700x463
2026-12-02 11:34:34 UTC  CROP  P17 P17_c02.jpg scan_box=726,1734,991,1847 size=700x298
2026-12-02 11:34:34 UTC  CROP  P19 P19_c01.jpg scan_box=589,1927,1193,2067 size=700x162
2026-12-02 11:34:34 UTC  CROP  P21 P21_c01.jpg scan_box=984,2203,1090,2270 size=700x442
2026-12-02 11:34:35 UTC  CROP  P23 P23_c01.jpg scan_box=792,2238,1040,2320 size=700x231
2026-12-02 11:34:35 UTC  CROP  P24 P24_c01.jpg scan_box=1038,2251,1258,2327 size=700x242
2026-12-02 11:34:35 UTC  CROP  P25 P25_c01.jpg scan_box=1251,2253,1555,2333 size=700x184
2026-12-02 11:34:35 UTC  CROP  P26 P26_c01.jpg scan_box=24,2005,260,2229 size=700x664 on=G05
2026-12-02 11:34:35 UTC  CROP  P28 P28_c01.jpg scan_box=3,15,478,470 size=700x671 on=page.jpg
2026-12-02 11:34:35 UTC  CROP  P28 P28_c02.jpg scan_box=0,378,367,905 size=487x700 on=page.jpg
2026-12-02 11:34:36 UTC  CROP  P29 P29_c01.jpg scan_box=970,129,1439,176 size=700x70 on=G01
2026-12-02 11:34:36 UTC  CROP  X01 X01_c01.jpg scan_box=232,1991,560,2060 size=700x147 on=G05
2026-12-02 11:36:27 UTC  CROP  P15 P15_c03.jpg scan_box=1398,1553,1655,1647 size=700x256
2026-12-02 11:36:27 UTC  READINGS  places=21 letters=41 seen_sha256=aed6269cd41f1672b483e69f763a8a6283227f887f20d82da2d8b6816c174d9c
2026-12-02 11:38:34 UTC  CROP  P29 P29_c02.jpg scan_box=23,2016,246,2226 size=700x659 on=G05
2026-12-02 11:40:02 UTC  CROP  P20 P20_c01.jpg scan_box=1372,2135,1454,2190 size=700x470
2026-12-02 11:42:07 UTC  APPLY  places=21 changed=12 page_sha256=a1437701771c9af074716e8c79af1f8b0701943137ac696f5ebff1605db461aa answers_sha256=5b6a528145de188ad9c0c3043fdfcc12dea0ed23b2f48064089fd00b107fa194 unknown_commands=0
2026-12-02 11:42:07 UTC  DONE  all conditions hold
2026-12-02 12:04:19 UTC  DONE  all conditions hold
```
