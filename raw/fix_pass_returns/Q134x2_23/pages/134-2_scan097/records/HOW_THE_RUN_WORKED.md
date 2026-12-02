# How the run worked: Q134x2_23_134-2_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_23_134-2_097

Page: cote 134-2, scan 97. Written by tools/done.py from out/progress.log, 2026-12-02 19:35:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:32:09 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=9
2026-12-02 19:32:56 UTC  CROP  P01 P01_c01.jpg scan_box=0,67,112,232 size=475x700 on=page.jpg
2026-12-02 19:32:57 UTC  CROP  P02 P02_c01.jpg scan_box=1152,308,1202,406 size=357x700
2026-12-02 19:32:58 UTC  CROP  P03 P03_c01.jpg scan_box=336,377,413,425 size=700x436
2026-12-02 19:32:59 UTC  CROP  P08 P08_c01.jpg scan_box=211,2002,464,2054 size=700x144
2026-12-02 19:32:59 UTC  CROP  P09 P09_c01.jpg scan_box=1436,2174,1489,2229 size=675x700
2026-12-02 19:33:42 UTC  CROP  P08 P08_c02.jpg scan_box=1192,1946,1424,1997 size=700x154 on=G04
2026-12-02 19:33:59 UTC  READINGS  places=5 letters=5 seen_sha256=ae283ce1a7f315c66934866d61fbf30c9539382b16afd05f868e54db2891cb74
2026-12-02 19:34:34 UTC  CROP  P02 P02_c02.jpg scan_box=1135,271,1233,398 size=540x700
2026-12-02 19:35:40 UTC  APPLY  places=5 changed=3 page_sha256=a31ac1dd59a77d13f2477fffadbeb05cb81333617a15998d50e80fa918799e77 answers_sha256=d1f245071002ca89cf6128fa4e60cca5932851eebf1bffd391b434b4125c19a9 unknown_commands=0
2026-12-02 19:35:40 UTC  DONE  all conditions hold
```
