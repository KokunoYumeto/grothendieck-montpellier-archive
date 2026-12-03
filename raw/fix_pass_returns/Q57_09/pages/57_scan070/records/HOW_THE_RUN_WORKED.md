# How the run worked: Q57_09_57_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_09_57_070

Page: cote 57, scan 70. Written by tools/done.py from out/progress.log, 2026-12-03 14:36:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:32:25 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=9
2026-12-03 14:33:30 UTC  CROP  P01 P01_c01.jpg scan_box=1122,241,1243,302 size=700x353
2026-12-03 14:33:30 UTC  CROP  P02 P02_c01.jpg scan_box=564,306,698,431 size=700x653
2026-12-03 14:33:30 UTC  CROP  P02 P02_c02.jpg scan_box=746,318,1069,441 size=700x267
2026-12-03 14:33:31 UTC  CROP  P03 P03_c01.jpg scan_box=615,470,959,603 size=700x271
2026-12-03 14:33:31 UTC  CROP  P03 P03_c02.jpg scan_box=943,534,1186,612 size=700x225
2026-12-03 14:33:31 UTC  CROP  P05 P05_c01.jpg scan_box=358,852,595,929 size=700x227
2026-12-03 14:33:31 UTC  CROP  P06 P06_c01.jpg scan_box=749,807,1153,870 size=700x109
2026-12-03 14:33:31 UTC  CROP  P06 P06_c02.jpg scan_box=1215,814,1597,887 size=700x134
2026-12-03 14:33:31 UTC  CROP  P07 P07_c01.jpg scan_box=984,870,1111,917 size=700x259
2026-12-03 14:33:32 UTC  CROP  P08 P08_c01.jpg scan_box=715,941,1255,1017 size=700x99
2026-12-03 14:33:32 UTC  CROP  P09 P09_c01.jpg scan_box=562,1150,871,1313 size=700x369 on=page.jpg
2026-12-03 14:34:37 UTC  READINGS  places=8 letters=16 seen_sha256=41a851bffb878d2458d77e0fb75670f18db7d3621889d67d96c4ca5f737615fc
2026-12-03 14:36:14 UTC  APPLY  places=8 changed=1 page_sha256=1b5b343cc0a6a64c480e2b1521a0748b86db91b6793e4e1eb930e3dfcb78f856 answers_sha256=5eb6c27d551aa14ea47aae1c6acc2fc4fe7dd1c8803ed94315e149d0c388bef9 unknown_commands=0
2026-12-03 14:36:14 UTC  DONE  all conditions hold
```
