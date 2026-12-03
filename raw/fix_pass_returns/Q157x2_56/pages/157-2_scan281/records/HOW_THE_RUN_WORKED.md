# How the run worked: Q157x2_56_157-2_281

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_56_157-2_281

Page: cote 157-2, scan 281. Written by tools/done.py from out/progress.log, 2026-12-03 18:36:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:27:02 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=13
2026-12-03 18:27:49 UTC  CROP  P01 P01_c01.jpg scan_box=1070,182,1173,257 size=700x510
2026-12-03 18:27:49 UTC  CROP  P01 P01_c02.jpg scan_box=1301,196,1572,277 size=700x209
2026-12-03 18:27:50 UTC  CROP  P05 P05_c01.jpg scan_box=482,570,580,638 size=700x486
2026-12-03 18:27:50 UTC  CROP  P05 P05_c02.jpg scan_box=718,564,871,640 size=700x348
2026-12-03 18:27:50 UTC  CROP  P11 P11_c01.jpg scan_box=1258,2014,1415,2092 size=700x348
2026-12-03 18:27:50 UTC  CROP  P12 P12_c01.jpg scan_box=260,2216,370,2297 size=700x515
2026-12-03 18:27:51 UTC  CROP  P13 P13_c01.jpg scan_box=802,2156,1103,2245 size=700x207
2026-12-03 18:27:51 UTC  CROP  X01 X01_c01.jpg scan_box=937,872,1066,947 size=700x407 on=G03
2026-12-03 18:28:57 UTC  CROP  P01 P01_c03.jpg scan_box=335,1488,830,1605 size=700x165 on=page.jpg
2026-12-03 18:29:40 UTC  READINGS  places=5 letters=5 seen_sha256=0004c0f8244206c8c20b6b9d6907bc51cdd26978ea896e373d3c9db5357654ee
2026-12-03 18:32:03 UTC  APPLY  places=5 changed=5 page_sha256=d139694259ce1f72511cc6970fb2b127703e83e0e9021b81180b1b8138898833 answers_sha256=63dc788df7ec0b715a2e272c56b817442cdd8b294f5ad640173c2e7714aceea7 unknown_commands=0
2026-12-03 18:32:04 UTC  DONE  all conditions hold
2026-12-03 18:36:16 UTC  DONE  all conditions hold
```
