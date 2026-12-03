# How the run worked: Q137_06_137_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_06_137_022

Page: cote 137, scan 22. Written by tools/done.py from out/progress.log, 2026-12-03 14:10:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:05:58 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=15
2026-12-03 14:06:59 UTC  CROP  P01 P01_c01.jpg scan_box=508,50,744,157 size=700x317
2026-12-03 14:06:59 UTC  CROP  P02 P02_c01.jpg scan_box=948,277,1194,395 size=700x336
2026-12-03 14:06:59 UTC  CROP  P03 P03_c01.jpg scan_box=687,459,994,586 size=700x290
2026-12-03 14:06:59 UTC  CROP  P03 P03_c02.jpg scan_box=1252,441,1418,515 size=700x312
2026-12-03 14:07:00 UTC  CROP  P04 P04_c01.jpg scan_box=741,671,855,772 size=700x620
2026-12-03 14:07:00 UTC  CROP  P05 P05_c01.jpg scan_box=972,882,1199,971 size=700x274
2026-12-03 14:07:00 UTC  CROP  P06 P06_c01.jpg scan_box=597,1024,983,1131 size=700x194
2026-12-03 14:07:00 UTC  CROP  P07 P07_c01.jpg scan_box=701,1216,1014,1338 size=700x273
2026-12-03 14:07:00 UTC  CROP  P08 P08_c01.jpg scan_box=779,1380,1049,1498 size=700x306
2026-12-03 14:07:01 UTC  CROP  P08 P08_c02.jpg scan_box=725,1525,1120,1655 size=700x230
2026-12-03 14:07:01 UTC  CROP  P09 P09_c01.jpg scan_box=820,1661,1078,1748 size=700x236
2026-12-03 14:07:01 UTC  CROP  P10 P10_c01.jpg scan_box=291,1819,524,1877 size=700x174
2026-12-03 14:07:01 UTC  CROP  P11 P11_c01.jpg scan_box=551,1755,763,1873 size=700x390
2026-12-03 14:07:01 UTC  CROP  P15 P15_c01.jpg scan_box=951,1880,1351,1979 size=700x173
2026-12-03 14:08:08 UTC  READINGS  places=12 letters=24 seen_sha256=d91cfabfba68415c42696927cbe63b203b49c222b95299e56a184b5650e8fcf7
2026-12-03 14:09:02 UTC  CROP  P06 P06_c02.jpg scan_box=473,1067,586,1122 size=700x341
2026-12-03 14:09:02 UTC  CROP  P02 P02_c02.jpg scan_box=840,292,934,360 size=700x506
2026-12-03 14:09:02 UTC  CROP  P01 P01_c02.jpg scan_box=1062,54,1262,188 size=700x469
2026-12-03 14:09:02 UTC  CROP  P05 P05_c02.jpg scan_box=618,871,907,985 size=700x276
2026-12-03 14:09:02 UTC  CROP  P08 P08_c03.jpg scan_box=840,1488,891,1541 size=674x700
2026-12-03 14:10:14 UTC  APPLY  places=12 changed=5 page_sha256=a8088b8b8545d125fafbf6a41989c72e961660d4769df1d4c3ecaf5424e1009e answers_sha256=856da68e3b70ee029605c1f4bc5897944c93e83c5ccd0d143dad29bf1c9c434b unknown_commands=0
2026-12-03 14:10:14 UTC  DONE  all conditions hold
```
