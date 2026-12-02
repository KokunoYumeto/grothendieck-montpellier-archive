# How the run worked: Q21_04_21_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_04_21_026

Page: cote 21, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 09:46:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 14 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:37:20 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=19
2026-12-02 09:38:45 UTC  CROP  P01 P01_c01.jpg scan_box=526,78,639,183 size=700x650
2026-12-02 09:38:45 UTC  CROP  P01 P01_c02.jpg scan_box=731,69,861,172 size=700x555
2026-12-02 09:38:45 UTC  CROP  P01 P01_c03.jpg scan_box=1051,86,1152,195 size=649x700
2026-12-02 09:38:45 UTC  CROP  P01 P01_c04.jpg scan_box=1096,228,1166,320 size=533x700
2026-12-02 09:38:46 UTC  CROP  P02 P02_c01.jpg scan_box=364,460,671,617 size=700x358 on=page.jpg
2026-12-02 09:38:46 UTC  CROP  P05 P05_c01.jpg scan_box=410,784,630,877 size=700x296
2026-12-02 09:38:46 UTC  CROP  P06 P06_c01.jpg scan_box=727,809,971,870 size=700x175
2026-12-02 09:38:46 UTC  CROP  P08 P08_c01.jpg scan_box=795,1006,989,1082 size=700x274
2026-12-02 09:38:46 UTC  CROP  P12 P12_c01.jpg scan_box=1168,1207,1620,1320 size=700x175
2026-12-02 09:38:47 UTC  CROP  P13 P13_c01.jpg scan_box=1169,1332,1426,1408 size=700x207
2026-12-02 09:38:47 UTC  CROP  P14 P14_c01.jpg scan_box=688,1481,902,1574 size=700x304
2026-12-02 09:38:47 UTC  CROP  P14 P14_c02.jpg scan_box=898,1485,982,1567 size=700x683
2026-12-02 09:38:47 UTC  CROP  P14 P14_c03.jpg scan_box=1158,1489,1371,1559 size=700x230
2026-12-02 09:38:47 UTC  CROP  P17 P17_c01.jpg scan_box=752,1679,986,1786 size=700x320
2026-12-02 09:38:47 UTC  CROP  P17 P17_c02.jpg scan_box=985,1689,1065,1757 size=700x595
2026-12-02 09:38:48 UTC  CROP  P17 P17_c03.jpg scan_box=1156,1674,1376,1779 size=700x334
2026-12-02 09:38:48 UTC  CROP  P18 P18_c01.jpg scan_box=764,1906,1017,1988 size=700x227
2026-12-02 09:38:48 UTC  CROP  P19 P19_c01.jpg scan_box=1084,1980,1190,2095 size=645x700
2026-12-02 09:40:28 UTC  CROP  P03 P03_c01.jpg scan_box=666,479,839,629 size=700x607 on=page.jpg
2026-12-02 09:40:29 UTC  READINGS  places=14 letters=28 seen_sha256=1fcb3f4d866b73cbe58b4098095ca9bbc1e98d4f8e570e0b1d9eb0c94264907e
2026-12-02 09:42:56 UTC  APPLY  places=14 changed=4 page_sha256=9a9d771c5a96f7a03a67c8c0076fe1bf5eac8837081242b7b76d466493d71754 answers_sha256=90da6f8ed2b79163efb1945c4d0e92f2e77eb801b8b5802545f01b892f11145d unknown_commands=0
2026-12-02 09:42:56 UTC  DONE  all conditions hold
2026-12-02 09:45:31 UTC  APPLY  places=14 changed=4 page_sha256=9a9d771c5a96f7a03a67c8c0076fe1bf5eac8837081242b7b76d466493d71754 answers_sha256=6c37518acd0134555379f8214b52d3e9f45ac74a95a19125a2a2a191023ac220 unknown_commands=0
2026-12-02 09:45:31 UTC  DONE  all conditions hold
2026-12-02 09:46:15 UTC  DONE  all conditions hold
```
