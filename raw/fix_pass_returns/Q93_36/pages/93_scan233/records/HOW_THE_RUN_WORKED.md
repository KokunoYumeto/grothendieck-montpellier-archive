# How the run worked: Q93_36_93_233

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_36_93_233

Page: cote 93, scan 233. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:04:26 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=12
2026-12-02 13:04:59 UTC  CROP  P02 P02_c01.jpg scan_box=570,167,756,257 size=700x339
2026-12-02 13:05:00 UTC  CROP  P02 P02_c02.jpg scan_box=819,198,1022,267 size=700x238
2026-12-02 13:05:01 UTC  CROP  P03 P03_c01.jpg scan_box=513,420,745,515 size=700x287
2026-12-02 13:05:02 UTC  CROP  P03 P03_c02.jpg scan_box=848,436,1041,533 size=700x352
2026-12-02 13:05:03 UTC  CROP  P04 P04_c01.jpg scan_box=349,524,464,611 size=700x530
2026-12-02 13:05:04 UTC  CROP  P09 P09_c01.jpg scan_box=276,1080,409,1170 size=700x474
2026-12-02 13:05:05 UTC  CROP  P10 P10_c01.jpg scan_box=992,1056,1113,1127 size=700x411
2026-12-02 13:05:06 UTC  CROP  P11 P11_c01.jpg scan_box=225,1175,375,1241 size=700x308
2026-12-02 13:05:53 UTC  READINGS  places=6 letters=11 seen_sha256=cd9f72e8919ac220be27fa1bab3a22fa02004219b4b95eff917de1e8b1163fb5
2026-12-02 13:07:09 UTC  APPLY  places=6 changed=3 page_sha256=96db5b85d8a48cb09b88815d6d5797253150dbec2e23dc5a7f41e91623e01b1a answers_sha256=9af013c6904d61e9eff143bdece89e385b1fc3b44824349f1a8234afaa4320fc unknown_commands=0
2026-12-02 13:07:09 UTC  DONE  all conditions hold
2026-12-02 13:29:03 UTC  DONE  all conditions hold
```
