# How the run worked: Q157x4_66_157-4_331

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_66_157-4_331

Page: cote 157-4, scan 331. Written by tools/done.py from out/progress.log, 2026-12-03 15:51:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:00 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=14
2026-12-03 15:48:42 UTC  CROP  P02 P02_c01.jpg scan_box=1156,152,1377,268 size=700x367
2026-12-03 15:48:43 UTC  CROP  P03 P03_c01.jpg scan_box=245,309,618,431 size=700x229
2026-12-03 15:48:43 UTC  CROP  P04 P04_c01.jpg scan_box=717,285,1113,422 size=700x242
2026-12-03 15:48:43 UTC  CROP  P05 P05_c01.jpg scan_box=1171,293,1604,423 size=700x210
2026-12-03 15:48:44 UTC  CROP  P06 P06_c01.jpg scan_box=617,511,837,613 size=700x325
2026-12-03 15:48:44 UTC  CROP  P06 P06_c02.jpg scan_box=830,519,1041,627 size=700x358
2026-12-03 15:48:44 UTC  CROP  P07 P07_c01.jpg scan_box=276,1257,999,1402 size=700x140
2026-12-03 15:48:44 UTC  CROP  P09 P09_c01.jpg scan_box=292,1510,506,1610 size=700x327
2026-12-03 15:49:45 UTC  READINGS  places=7 letters=7 seen_sha256=5b77b2fab1a90b1903be09730e194c33c4cb8024cafa49e662edab14f8909e15
2026-12-03 15:51:14 UTC  CROP  P07 P07_c02.jpg scan_box=285,1339,351,1426 size=531x700
2026-12-03 15:51:49 UTC  APPLY  places=7 changed=5 page_sha256=5aca23934bc7165b5b6bcebff2b4438074d77faafe8f9f585b81c5fedf5c0fd0 answers_sha256=4664a9cd5ce0efe6f03507eb8468f4f697d94bc524408f446f61810e1d83bd6b unknown_commands=0
2026-12-03 15:51:49 UTC  DONE  all conditions hold
```
