# How the run worked: Q157x4_38_157-4_193

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_38_157-4_193

Page: cote 157-4, scan 193. Written by tools/done.py from out/progress.log, 2026-12-03 16:28:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:22:26 UTC  PLACES  places=4 pictures=5 his=0 placed_by_map=14
2026-12-03 16:23:23 UTC  CROP  P02 P02_c01.jpg scan_box=1085,117,1174,184 size=700x527
2026-12-03 16:23:23 UTC  CROP  P04 P04_c01.jpg scan_box=1011,361,1085,426 size=700x615
2026-12-03 16:23:23 UTC  CROP  P06 P06_c01.jpg scan_box=341,650,463,750 size=700x574
2026-12-03 16:23:23 UTC  CROP  P09 P09_c01.jpg scan_box=728,1661,873,1745 size=700x406
2026-12-03 16:24:01 UTC  READINGS  places=4 letters=4 seen_sha256=6a8421376058997e75d53d8ea158b0ca99bb7365ebaec13289bad2c748c78440
2026-12-03 16:24:43 UTC  CROP  X01 X01_c01.jpg scan_box=569,464,733,540 size=700x324 on=G02
2026-12-03 16:24:43 UTC  CROP  X02 X02_c01.jpg scan_box=691,2279,1048,2340 size=700x120 on=G05
2026-12-03 16:24:43 UTC  CROP  X03 X03_c01.jpg scan_box=665,1084,955,1181 size=700x234 on=G03
2026-12-03 16:27:47 UTC  APPLY  places=4 changed=4 page_sha256=6f0945bae8ff56c675211449525df4196316f59a5b8f7cb2c84384ee2945147e answers_sha256=980de5fe865a71ac0ba1d37ef290449203aa61bc6130f4671be9cc334b085cd8 unknown_commands=0
2026-12-03 16:27:47 UTC  DONE  all conditions hold
2026-12-03 16:28:13 UTC  DONE  all conditions hold
```
