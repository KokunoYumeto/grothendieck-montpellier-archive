# How the run worked: FIXA08_43_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA08_43_030

Page: cote 43, scan 30. Written by tools/done.py from out/progress.log, 2026-12-01 11:23:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:54:21 UTC  PLACES  places=9 pictures=7 his=0 placed_by_map=0
2026-12-01 10:54:51 UTC  CROP  P01 P01_c01.jpg scan_box=864,177,1223,279 size=700x199
2026-12-01 10:54:52 UTC  CROP  P02 P02_c01.jpg scan_box=335,395,789,579 size=700x284
2026-12-01 10:54:52 UTC  CROP  P02 P02_c02.jpg scan_box=1004,367,1373,545 size=700x338
2026-12-01 10:54:53 UTC  CROP  P03 P03_c01.jpg scan_box=534,586,1073,702 size=700x151 on=page.jpg
2026-12-01 10:54:53 UTC  CROP  P04 P04_c01.jpg scan_box=612,1223,962,1443 size=700x440
2026-12-01 10:54:54 UTC  CROP  P04 P04_c02.jpg scan_box=999,1191,1231,1370 size=700x540
2026-12-01 10:55:01 UTC  CROP  P04 P04_c03.jpg scan_box=1465,1198,1621,1330 size=700x592
2026-12-01 10:55:02 UTC  CROP  P05 P05_c01.jpg scan_box=981,1475,1396,1607 size=700x223 on=page.jpg
2026-12-01 10:55:02 UTC  CROP  P07 P07_c01.jpg scan_box=429,1958,686,2062 size=700x283
2026-12-01 10:55:03 UTC  CROP  P08 P08_c01.jpg scan_box=917,1951,1080,2047 size=700x412
2026-12-01 10:55:03 UTC  CROP  P09 P09_c01.jpg scan_box=43,1283,427,1519 size=700x430 on=page.jpg
2026-12-01 10:55:20 UTC  READINGS  places=9 letters=14 seen_sha256=f342c824d0ad8762e6464707e6e82d068d17919b812367b38f2601cd8a6c5152
2026-12-01 10:55:42 UTC  APPLY  places=9 changed=6 page_sha256=e8585168fde4e65c707eff682770e127c71180cf6d0a1b86a8099eedda056cf7 answers_sha256=8d7512e40beba131404908490fa45384ec4865842bec384cbac4be273136c96e unknown_commands=0
2026-12-01 10:55:52 UTC  DONE  all conditions hold
2026-12-01 11:23:22 UTC  DONE  all conditions hold
```
