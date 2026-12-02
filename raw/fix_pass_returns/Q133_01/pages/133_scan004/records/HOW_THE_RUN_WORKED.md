# How the run worked: Q133_01_133_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_01_133_004

Page: cote 133, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 13:34:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:05:11 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=9
2026-12-02 13:06:17 UTC  CROP  P01 P01_c01.jpg scan_box=30,19,292,131 size=700x299
2026-12-02 13:06:17 UTC  CROP  P01 P01_c02.jpg scan_box=714,28,816,114 size=700x590
2026-12-02 13:06:17 UTC  CROP  P02 P02_c01.jpg scan_box=36,123,285,225 size=700x287
2026-12-02 13:06:17 UTC  CROP  P02 P02_c02.jpg scan_box=688,119,862,191 size=700x290
2026-12-02 13:06:18 UTC  CROP  P04 P04_c01.jpg scan_box=609,389,1036,567 size=700x292
2026-12-02 13:06:18 UTC  CROP  P05 P05_c01.jpg scan_box=130,612,625,733 size=700x171
2026-12-02 13:06:18 UTC  CROP  P05 P05_c02.jpg scan_box=959,571,1559,954 size=700x447
2026-12-02 13:06:18 UTC  CROP  P06 P06_c01.jpg scan_box=405,1169,664,1337 size=700x454
2026-12-02 13:06:19 UTC  CROP  P06 P06_c02.jpg scan_box=671,1167,864,1348 size=700x656
2026-12-02 13:06:19 UTC  CROP  P07 P07_c01.jpg scan_box=171,1451,415,1718 size=640x700 on=page.jpg
2026-12-02 13:06:19 UTC  CROP  P08 P08_c01.jpg scan_box=645,1521,864,1616 size=700x304
2026-12-02 13:06:19 UTC  CROP  P09 P09_c01.jpg scan_box=475,1613,611,1687 size=700x381
2026-12-02 13:06:20 UTC  CROP  X01 X01_c01.jpg scan_box=1180,394,1671,542 size=700x211 on=page.jpg
2026-12-02 13:07:33 UTC  READINGS  places=8 letters=16 seen_sha256=2abe0670ece9ff91511fb84dba71e4a0c1c3b7003e3184471d8738cd8f2dd321
2026-12-02 13:08:44 UTC  CROP  P04 P04_c02.jpg scan_box=668,506,758,564 size=700x451
2026-12-02 13:10:26 UTC  APPLY  places=8 changed=5 page_sha256=7a35d18fe3672dfab64c64daab0fe9213cab6f7c13cfb442cb066089ba4ac297 answers_sha256=e3cf358a36bb9c338fe3b295d513dea0b4f6f91618a15b55521490d8fe2dea0d unknown_commands=0
2026-12-02 13:10:26 UTC  DONE  all conditions hold
2026-12-02 13:34:34 UTC  DONE  all conditions hold
```
