# How the run worked: Q134x2_27_134-2_144

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_27_134-2_144

Page: cote 134-2, scan 144. Written by tools/done.py from out/progress.log, 2026-12-02 12:35:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 6 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:30:55 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=6
2026-12-02 12:31:49 UTC  CROP  P01 P01_c01.jpg scan_box=286,628,372,682 size=700x440
2026-12-02 12:31:49 UTC  CROP  P02 P02_c01.jpg scan_box=425,628,514,677 size=700x385
2026-12-02 12:31:50 UTC  CROP  P03 P03_c01.jpg scan_box=564,612,632,675 size=700x649
2026-12-02 12:31:50 UTC  CROP  P04 P04_c01.jpg scan_box=664,612,717,675 size=589x700
2026-12-02 12:31:50 UTC  CROP  P05 P05_c01.jpg scan_box=1143,623,1382,677 size=700x158
2026-12-02 12:32:12 UTC  READINGS  places=6 letters=12 seen_sha256=9ca9c9851d3c97281de695a12e806ed3ff9371022289c6d6fe4caf5163af53ea
2026-12-02 12:33:04 UTC  CROP  X01 X01_c01.jpg scan_box=686,534,750,614 size=560x700 on=page.jpg
2026-12-02 12:34:08 UTC  APPLY  places=6 changed=0 page_sha256=21b06a46f4c47d49c9b38748936d52311fd133ad83ddeba705524e248d7cf272 answers_sha256=e55c992c1999c1d33383d4e734f42e7150ab1e50a49872a9ce6aaf18b5ae118c unknown_commands=0
2026-12-02 12:34:08 UTC  DONE  all conditions hold
2026-12-02 12:35:50 UTC  DONE  all conditions hold
```
