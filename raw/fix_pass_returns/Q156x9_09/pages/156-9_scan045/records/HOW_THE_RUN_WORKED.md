# How the run worked: Q156x9_09_156-9_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_09_156-9_045

Page: cote 156-9, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:30:49 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=14
2026-12-03 15:31:46 UTC  CROP  P01 P01_c01.jpg scan_box=564,537,1005,653 size=700x184
2026-12-03 15:31:47 UTC  CROP  P02 P02_c01.jpg scan_box=840,653,977,723 size=700x358
2026-12-03 15:31:47 UTC  CROP  P04 P04_c01.jpg scan_box=883,723,1132,877 size=700x433
2026-12-03 15:31:47 UTC  CROP  P04 P04_c02.jpg scan_box=1115,734,1461,870 size=700x275
2026-12-03 15:31:47 UTC  CROP  P05 P05_c01.jpg scan_box=677,893,1278,980 size=700x101
2026-12-03 15:31:48 UTC  CROP  P06 P06_c01.jpg scan_box=621,1127,709,1190 size=700x501
2026-12-03 15:31:48 UTC  CROP  P07 P07_c01.jpg scan_box=247,1641,379,1724 size=700x440
2026-12-03 15:31:49 UTC  CROP  P08 P08_c01.jpg scan_box=510,1622,827,1720 size=700x216
2026-12-03 15:31:49 UTC  CROP  P09 P09_c01.jpg scan_box=248,1940,572,2044 size=700x225
2026-12-03 15:31:49 UTC  CROP  P10 P10_c01.jpg scan_box=629,1963,917,2070 size=700x260
2026-12-03 15:31:50 UTC  CROP  P10 P10_c02.jpg scan_box=1248,1942,1614,2057 size=700x220
2026-12-03 15:32:41 UTC  READINGS  places=9 letters=17 seen_sha256=e51a4b0859a4c437afc1d17c916f3a6223e57b5187d7b620c97876ba3fba9f30
2026-12-03 15:32:58 UTC  CROP  P09 P09_c02.jpg scan_box=1333,1802,1549,1891 size=700x288
2026-12-03 15:34:13 UTC  APPLY  places=9 changed=6 page_sha256=31aa542655f228bba8547db31c75bd6c3c0f6d62310c19752728143f4eccf892 answers_sha256=de9a55b60b81a60a7cafac6897c1fdeba5aae617c6864ffa9f7bcb44f0440289 unknown_commands=0
2026-12-03 15:34:13 UTC  DONE  all conditions hold
```
