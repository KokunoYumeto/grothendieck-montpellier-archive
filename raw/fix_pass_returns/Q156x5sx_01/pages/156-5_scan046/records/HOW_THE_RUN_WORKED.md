# How the run worked: Q156x5sx_01_156-5_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5sx_01_156-5_046

Page: cote 156-5, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 15:57:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:52:35 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=2
2026-12-02 15:53:37 UTC  CROP  P03 P03_c01.jpg scan_box=1043,310,1160,413 size=700x616
2026-12-02 15:53:37 UTC  CROP  P07 P07_c01.jpg scan_box=981,1269,1397,1392 size=700x207
2026-12-02 15:53:37 UTC  CROP  P07 P07_c02.jpg scan_box=478,1330,994,1489 size=700x216
2026-12-02 15:53:38 UTC  CROP  P07 P07_c03.jpg scan_box=1103,1362,1548,1506 size=700x227
2026-12-02 15:54:37 UTC  READINGS  places=2 letters=4 seen_sha256=1b38b30f68b6a7bfe4cbb3fa2583936f9cb7eaa345aa9c60dfe1ae6ded4e448d
2026-12-02 15:56:30 UTC  APPLY  places=2 changed=1 page_sha256=0a243eb6024c840ad5c20836f0fc91f7431c0f450f53c1c1149bea370ef867ed answers_sha256=44b242e5b508472b0d46cb8dc2f449fd15927a6963cff0e94416b4b6227182c4 unknown_commands=1
2026-12-02 15:56:30 UTC  DONE  all conditions hold
2026-12-02 15:57:25 UTC  APPLY  places=2 changed=1 page_sha256=d4488b94db511de0e45bc97be8cdefa8a10d9b4be405d00894d96f210f17fac3 answers_sha256=eabba26576fd4948b0c1d7fdeea26dc3b728c8878b7422548a820a8ecc36f5ed unknown_commands=0
2026-12-02 15:57:25 UTC  DONE  all conditions hold
```
