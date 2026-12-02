# How the run worked: Q158_09_158_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_09_158_049

Page: cote 158, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 10 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 21 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:08:21 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=20
2026-12-02 09:10:32 UTC  CROP  P01 P01_c01.jpg scan_box=79,144,677,199 size=700x64
2026-12-02 09:10:33 UTC  CROP  P02 P02_c01.jpg scan_box=814,141,1038,194 size=700x166
2026-12-02 09:10:33 UTC  CROP  P03 P03_c01.jpg scan_box=155,193,586,251 size=700x94
2026-12-02 09:10:33 UTC  CROP  P04 P04_c01.jpg scan_box=179,309,554,366 size=700x106
2026-12-02 09:10:33 UTC  CROP  P05 P05_c01.jpg scan_box=931,304,1358,358 size=700x89
2026-12-02 09:10:33 UTC  CROP  P06 P06_c01.jpg scan_box=257,345,479,397 size=700x164
2026-12-02 09:10:34 UTC  CROP  P07 P07_c01.jpg scan_box=819,338,1457,392 size=700x59
2026-12-02 09:10:34 UTC  CROP  P08 P08_c01.jpg scan_box=816,377,1452,428 size=700x56
2026-12-02 09:10:34 UTC  CROP  P09 P09_c01.jpg scan_box=182,458,537,511 size=700x105
2026-12-02 09:10:34 UTC  CROP  P10 P10_c01.jpg scan_box=81,514,554,585 size=700x105
2026-12-02 09:10:34 UTC  CROP  P11 P11_c01.jpg scan_box=821,522,925,577 size=700x370
2026-12-02 09:10:35 UTC  CROP  P12 P12_c01.jpg scan_box=436,638,636,770 size=700x462
2026-12-02 09:10:35 UTC  CROP  P12 P12_c02.jpg scan_box=322,772,734,882 size=700x187
2026-12-02 09:10:35 UTC  CROP  P13 P13_c01.jpg scan_box=1297,518,1474,612 size=700x372
2026-12-02 09:10:35 UTC  CROP  P14 P14_c01.jpg scan_box=1193,690,1257,733 size=700x470
2026-12-02 09:10:35 UTC  CROP  P15 P15_c01.jpg scan_box=1249,686,1529,733 size=700x118
2026-12-02 09:10:36 UTC  CROP  P16 P16_c01.jpg scan_box=1177,732,1217,800 size=412x700
2026-12-02 09:10:36 UTC  CROP  P17 P17_c01.jpg scan_box=1210,783,1265,846 size=611x700
2026-12-02 09:10:36 UTC  CROP  P18 P18_c01.jpg scan_box=1212,729,1258,786 size=565x700
2026-12-02 09:10:36 UTC  CROP  P19 P19_c01.jpg scan_box=1266,731,1486,825 size=700x299
2026-12-02 09:10:36 UTC  CROP  P20 P20_c01.jpg scan_box=690,1001,836,1091 size=700x432
2026-12-02 09:10:36 UTC  CROP  P21 P21_c01.jpg scan_box=584,1338,977,1636 size=700x531
2026-12-02 09:10:36 UTC  CROP  P22 P22_c01.jpg scan_box=268,1632,568,1797 size=700x385
2026-12-02 09:10:37 UTC  CROP  P23 P23_c01.jpg scan_box=1335,1811,1620,2108 size=672x700
2026-12-02 09:10:37 UTC  CROP  P23 P23_c02.jpg scan_box=1049,1618,1382,1775 size=700x330 on=G03
2026-12-02 09:10:37 UTC  CROP  P24 P24_c01.jpg scan_box=338,2101,559,2300 size=700x630
2026-12-02 09:11:53 UTC  READINGS  places=24 letters=48 seen_sha256=580cef9abcb25170b6b8b4469391fd9aefc4bc2df3a9ee13a90d09328885dc8f
2026-12-02 09:13:03 UTC  CROP  P12 P12_c03.jpg scan_box=1288,514,1463,605 size=700x364
2026-12-02 09:13:03 UTC  CROP  P13 P13_c02.jpg scan_box=431,643,632,765 size=700x425
2026-12-02 09:13:04 UTC  CROP  P22 P22_c02.jpg scan_box=625,1762,740,1844 size=700x499 on=G04
2026-12-02 09:15:08 UTC  APPLY  places=24 changed=2 page_sha256=01803ca161702c6d6a1d8d6880af9f4dcf00135cc76859a877b398f193977c5a answers_sha256=f2b3e3f5f64c250893b2d9409f7df54f4ee22be63cc6ea692f064c4a98a79e73 unknown_commands=0
2026-12-02 09:15:08 UTC  DONE  all conditions hold
2026-12-02 09:48:20 UTC  APPLY  places=24 changed=2 page_sha256=5850f57d44e22c72d7cd25e7b5a22aaa3f1169ea9ed1b1853e61509c9d4fd9ba answers_sha256=9dc24088e341a0ec5ded4ee557aa4dd4314921287c9e260a06f4dea85f811ee4 unknown_commands=0
2026-12-02 09:48:20 UTC  DONE  all conditions hold
2026-12-02 09:53:03 UTC  DONE  all conditions hold
```
