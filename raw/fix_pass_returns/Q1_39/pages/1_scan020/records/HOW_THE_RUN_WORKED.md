# How the run worked: Q1_39_1_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_39_1_020

Page: cote 1, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 09:38:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:04:34 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=9
2026-12-02 09:06:01 UTC  CROP  P01 P01_c01.jpg scan_box=180,31,769,158 size=700x151
2026-12-02 09:06:01 UTC  CROP  P02 P02_c01.jpg scan_box=415,35,1089,105 size=700x73
2026-12-02 09:06:02 UTC  CROP  P05 P05_c01.jpg scan_box=224,249,372,325 size=700x359
2026-12-02 09:06:02 UTC  CROP  P06 P06_c01.jpg scan_box=895,248,1219,342 size=700x203
2026-12-02 09:06:02 UTC  CROP  P08 P08_c01.jpg scan_box=570,441,914,530 size=700x181
2026-12-02 09:06:02 UTC  CROP  P09 P09_c01.jpg scan_box=480,1485,1008,1585 size=700x133
2026-12-02 09:06:02 UTC  CROP  P09 P09_c02.jpg scan_box=651,2029,1133,2135 size=700x154
2026-12-02 09:07:34 UTC  READINGS  places=6 letters=12 seen_sha256=07099a52103c048597b3e3824a64cb2fd2a64aa26f044e9e92c02023001c7c7e
2026-12-02 09:09:28 UTC  CROP  P09 P09_c03.jpg scan_box=680,1680,1219,1769 size=700x116
2026-12-02 09:09:28 UTC  CROP  X01 X01_c01.jpg scan_box=535,150,709,228 size=700x314 on=G01
2026-12-02 09:09:28 UTC  CROP  X02 X02_c01.jpg scan_box=1415,260,1680,330 size=700x185 on=G01
2026-12-02 09:12:38 UTC  APPLY  places=6 changed=7 page_sha256=52aa2e663749b33e2384779f6ec6f88f8ab2437e4ff772b37fc4bc088b53bdb1 answers_sha256=4121268b10941a7b9c83f40b3e3600becfff360a143ff8b263bd34e215993f29 unknown_commands=0
2026-12-02 09:12:38 UTC  DONE  all conditions hold
2026-12-02 09:38:42 UTC  DONE  all conditions hold
```
