# How the run worked: Q157x5_06_157-5_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_06_157-5_032

Page: cote 157-5, scan 32. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:14:07 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=22
2026-12-03 17:14:58 UTC  CROP  P02 P02_c01.jpg scan_box=1017,75,1117,171 size=700x672
2026-12-03 17:14:58 UTC  CROP  P03 P03_c01.jpg scan_box=918,182,1210,277 size=700x228
2026-12-03 17:14:58 UTC  CROP  P04 P04_c01.jpg scan_box=1074,389,1208,462 size=700x381
2026-12-03 17:14:58 UTC  CROP  P05 P05_c01.jpg scan_box=1501,587,1609,669 size=700x531
2026-12-03 17:14:58 UTC  CROP  P09 P09_c01.jpg scan_box=983,791,1295,882 size=700x204
2026-12-03 17:14:58 UTC  CROP  P12 P12_c01.jpg scan_box=282,1233,587,1354 size=700x278
2026-12-03 17:14:59 UTC  CROP  P18 P18_c01.jpg scan_box=717,1641,910,1755 size=700x413
2026-12-03 17:14:59 UTC  CROP  P22 P22_c01.jpg scan_box=689,1940,806,2037 size=700x580
2026-12-03 17:14:59 UTC  CROP  P22 P22_c02.jpg scan_box=629,2044,799,2125 size=700x334
2026-12-03 17:14:59 UTC  CROP  P22 P22_c03.jpg scan_box=1036,1976,1179,2075 size=700x485
2026-12-03 17:16:25 UTC  READINGS  places=8 letters=8 seen_sha256=f57a5d99601b53b247106bf1a25f610708d9590dcce27c488af2f426bad8d140
2026-12-03 17:17:30 UTC  CROP  X01 X01_c01.jpg scan_box=244,103,674,202 size=700x161 on=G01
2026-12-03 17:18:34 UTC  APPLY  places=8 changed=5 page_sha256=61af8676b6ba33836ad9d435b16f8124819bf8463a622916253fa432dadbb0a3 answers_sha256=0b4e0b1f5dfd4ce625042189560d275e14ebf625ae80d96b7ac8b9b7d9058229 unknown_commands=0
2026-12-03 17:18:34 UTC  DONE  all conditions hold
```
