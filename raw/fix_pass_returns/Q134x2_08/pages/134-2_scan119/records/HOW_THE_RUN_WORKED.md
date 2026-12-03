# How the run worked: Q134x2_08_134-2_119

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_08_134-2_119

Page: cote 134-2, scan 119. Written by tools/done.py from out/progress.log, 2026-12-03 08:28:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| a letter | 1 |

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
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:24:29 UTC  PLACES  places=1 pictures=5 his=1 placed_by_map=10
2026-12-03 08:25:21 UTC  CROP  P01 P01_c01.jpg scan_box=861,340,1184,530 size=700x412 on=G01
2026-12-03 08:25:21 UTC  CROP  P01 P01_c02.jpg scan_box=1092,308,1355,581 size=674x700 on=G01
2026-12-03 08:25:21 UTC  CROP  X01 X01_c01.jpg scan_box=1188,1814,1510,1935 size=700x263 on=page.jpg
2026-12-03 08:25:21 UTC  CROP  X02 X02_c01.jpg scan_box=630,1919,876,2032 size=700x322 on=page.jpg
2026-12-03 08:25:49 UTC  READINGS  places=1 letters=2 seen_sha256=c424f89253b792babf221b4a2f0013800e923f848c44f4fc0e1e269a7cec70aa
2026-12-03 08:28:05 UTC  APPLY  places=1 changed=0 page_sha256=6eef52c6c38b8b282b055b384539d39e6f6625c9f119b915012d934658bd7637 answers_sha256=2944dabda9d93c53495126a7997becbe4757e5ef539f7ebf5a49400f5681fa78 unknown_commands=0
2026-12-03 08:28:05 UTC  DONE  all conditions hold
2026-12-03 08:28:31 UTC  DONE  all conditions hold
```
