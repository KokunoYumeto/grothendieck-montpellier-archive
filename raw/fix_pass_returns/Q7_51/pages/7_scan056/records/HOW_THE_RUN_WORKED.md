# How the run worked: Q7_51_7_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q7_51_7_056

Page: cote 7, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:10:23 UTC  PLACES  places=10 pictures=2 his=0 placed_by_map=11
2026-12-02 13:11:25 UTC  CROP  P01 P01_c01.jpg scan_box=319,230,528,381 size=700x506
2026-12-02 13:11:25 UTC  CROP  P01 P01_c02.jpg scan_box=643,248,844,344 size=700x334
2026-12-02 13:11:25 UTC  CROP  P01 P01_c03.jpg scan_box=984,235,1272,359 size=700x301
2026-12-02 13:11:25 UTC  CROP  P02 P02_c01.jpg scan_box=900,436,1262,530 size=700x182
2026-12-02 13:11:26 UTC  CROP  P04 P04_c01.jpg scan_box=829,725,1234,845 size=700x207
2026-12-02 13:11:26 UTC  CROP  P05 P05_c01.jpg scan_box=300,897,608,1009 size=700x255
2026-12-02 13:11:26 UTC  CROP  P06 P06_c01.jpg scan_box=916,872,1087,970 size=700x401
2026-12-02 13:11:26 UTC  CROP  P07 P07_c01.jpg scan_box=1087,871,1377,978 size=700x258
2026-12-02 13:11:26 UTC  CROP  P08 P08_c01.jpg scan_box=1375,870,1600,969 size=700x308
2026-12-02 13:11:26 UTC  CROP  P09 P09_c01.jpg scan_box=293,1055,470,1154 size=700x392
2026-12-02 13:11:26 UTC  CROP  P11 P11_c01.jpg scan_box=282,1132,657,1276 size=700x269
2026-12-02 13:11:27 UTC  CROP  X01 X01_c01.jpg scan_box=400,15,1082,91 size=700x78 on=page.jpg
2026-12-02 13:12:30 UTC  CROP  X01 X01_c02.jpg scan_box=521,19,724,76 size=700x197 on=page.jpg
2026-12-02 13:12:56 UTC  READINGS  places=10 letters=20 seen_sha256=0aa5627e756585961aad316653a815daf5b102eff70af45ec9f469c8e1b5d30d
2026-12-02 13:14:23 UTC  APPLY  places=10 changed=2 page_sha256=e18af22934e4cf52984032c82a2bad403686e1b6c9e80721b204c734cf42dc52 answers_sha256=e2a7a00f13ee1babab6c92a6ded6059ac1a7dc96900c758a7be791ab152f5432 unknown_commands=0
2026-12-02 13:14:23 UTC  DONE  all conditions hold
2026-12-02 13:28:35 UTC  DONE  all conditions hold
```
