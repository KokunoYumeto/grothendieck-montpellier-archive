# How the run worked: Q157x5_77_157-5_388

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_77_157-5_388

Page: cote 157-5, scan 388. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:16:04 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=2
2026-12-03 20:16:09 UTC  CROP  P01 P01_c01.jpg scan_box=84,456,579,620 size=700x232
2026-12-03 20:16:10 UTC  CROP  P02 P02_c01.jpg scan_box=823,288,1457,580 size=700x322
2026-12-03 20:16:14 UTC  READINGS  places=1 letters=1 seen_sha256=16bafd240539099184b00131a24ea4a5b1f0bc2e3b4c13445b47a69cae6b6563
2026-12-03 20:16:19 UTC  CROP  P02 P02_c02.jpg scan_box=1143,97,1347,227 size=700x446
2026-12-03 20:16:29 UTC  APPLY  places=1 changed=1 page_sha256=4625685df41706cfb7ec99a5b643a4de88deb99b1b8ed193fc04e23a1ee60048 answers_sha256=ca03bad3d8d7a87bef3a011a301907e0e80c88f5020ea80c6cb249897546cbf4 unknown_commands=0
2026-12-03 20:16:29 UTC  DONE  all conditions hold
2026-12-03 20:18:02 UTC  DONE  all conditions hold
```
