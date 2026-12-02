# How the run worked: Q54_01_54_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q54_01_54_005

Page: cote 54, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:15:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 7 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: P12 (none (G02 x0.85)).

## The log

```
2026-12-02 08:55:15 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=31
2026-12-02 08:56:30 UTC  CROP  P01 P01_c01.jpg scan_box=340,74,484,143 size=700x335
2026-12-02 08:56:30 UTC  CROP  P02 P02_c01.jpg scan_box=214,165,462,265 size=700x282
2026-12-02 08:56:30 UTC  CROP  P02 P02_c02.jpg scan_box=909,165,1244,269 size=700x217
2026-12-02 08:56:30 UTC  CROP  P03 P03_c01.jpg scan_box=794,288,919,358 size=700x392
2026-12-02 08:56:30 UTC  CROP  P05 P05_c01.jpg scan_box=862,392,1126,463 size=700x188
2026-12-02 08:56:30 UTC  CROP  P06 P06_c01.jpg scan_box=841,476,1102,578 size=700x274
2026-12-02 08:56:31 UTC  CROP  P07 P07_c01.jpg scan_box=1210,474,1501,571 size=700x233
2026-12-02 08:56:31 UTC  CROP  P08 P08_c01.jpg scan_box=721,574,1114,661 size=700x155
2026-12-02 08:56:31 UTC  CROP  P11 P11_c01.jpg scan_box=1106,660,1334,768 size=700x332
2026-12-02 08:56:31 UTC  CROP  P14 P14_c01.jpg scan_box=1407,745,1523,827 size=700x495
2026-12-02 08:56:31 UTC  CROP  P15 P15_c01.jpg scan_box=252,890,415,975 size=700x365
2026-12-02 08:56:31 UTC  CROP  P16 P16_c01.jpg scan_box=973,976,1203,1064 size=700x268
2026-12-02 08:57:08 UTC  CROP  P18 P18_c01.jpg scan_box=539,1169,787,1259 size=700x254
2026-12-02 08:57:08 UTC  CROP  P19 P19_c01.jpg scan_box=254,1309,340,1402 size=647x700
2026-12-02 08:57:08 UTC  CROP  P20 P20_c01.jpg scan_box=1324,1271,1432,1375 size=700x674
2026-12-02 08:57:08 UTC  CROP  P21 P21_c01.jpg scan_box=331,1456,480,1522 size=700x310
2026-12-02 08:57:08 UTC  CROP  P22 P22_c01.jpg scan_box=505,1436,844,1532 size=700x198
2026-12-02 08:57:09 UTC  CROP  P23 P23_c01.jpg scan_box=506,1540,616,1654 size=675x700
2026-12-02 08:57:09 UTC  CROP  P25 P25_c01.jpg scan_box=495,1682,744,1784 size=700x287 on=G04
2026-12-02 08:57:09 UTC  CROP  P26 P26_c01.jpg scan_box=504,1807,780,1905 size=700x249 on=G04
2026-12-02 08:57:09 UTC  CROP  P27 P27_c01.jpg scan_box=779,1746,910,1815 size=700x369 on=G04
2026-12-02 08:57:09 UTC  CROP  P32 P32_c01.jpg scan_box=858,2008,1240,2097 size=700x163
2026-12-02 08:57:09 UTC  CROP  X01 X01_c01.jpg scan_box=571,1918,675,2008 size=700x606 on=G04
2026-12-02 08:57:10 UTC  CROP  X02 X02_c01.jpg scan_box=764,1911,867,2008 size=700x659 on=G04
2026-12-02 08:57:44 UTC  CROP  P02 P02_c03.jpg scan_box=494,178,855,243 size=700x126
2026-12-02 08:57:44 UTC  CROP  P13 P13_c01.jpg scan_box=799,771,1000,856 size=700x296
2026-12-02 08:58:58 UTC  READINGS  places=24 letters=45 seen_sha256=273aebb7eac8a834f1e40ba44cc03f25d4ad6257372a6db95ce7fa28e1aa340a
2026-12-02 09:00:13 UTC  CROP  P03 P03_c02.jpg scan_box=786,278,1024,368 size=700x265
2026-12-02 09:01:49 UTC  APPLY  places=24 changed=19 page_sha256=0f24d2dcd8acece20860248df5b2f9bfc3acd8eab64ac21c8827aba6f2ea3238 answers_sha256=d21fafdbf7dcbc04ecaa9f7a5b9440baef7bdb990e1314b4cde467e10e8e2a5a unknown_commands=0
2026-12-02 09:01:49 UTC  DONE  all conditions hold
2026-12-02 09:14:53 UTC  APPLY  places=24 changed=19 page_sha256=0f24d2dcd8acece20860248df5b2f9bfc3acd8eab64ac21c8827aba6f2ea3238 answers_sha256=0356b5efb2bc0d256a3e3c33bac0423192e78c32b37430922686b45d5082f9a4 unknown_commands=0
2026-12-02 09:14:53 UTC  DONE  all conditions hold
2026-12-02 09:15:55 UTC  DONE  all conditions hold
```
