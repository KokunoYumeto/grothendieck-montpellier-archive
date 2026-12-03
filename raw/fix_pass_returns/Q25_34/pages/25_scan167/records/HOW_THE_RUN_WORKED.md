# How the run worked: Q25_34_25_167

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_34_25_167

Page: cote 25, scan 167. Written by tools/done.py from out/progress.log, 2026-12-03 15:42:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:48 UTC  PLACES  places=1 pictures=3 his=0 placed_by_map=11
2026-12-03 15:37:06 UTC  CROP  P08 P08_c01.jpg scan_box=261,1522,326,1586 size=700x689
2026-12-03 15:37:06 UTC  CROP  X01 X01_c01.jpg scan_box=660,1283,718,1326 size=700x519 on=G02
2026-12-03 15:37:06 UTC  CROP  P05 P05_c01.jpg scan_box=1055,1279,1106,1328 size=700x673 on=G02
2026-12-03 15:37:22 UTC  READINGS  places=1 letters=1 seen_sha256=c2b23b5f6a93dcf10f51c871346055dc10f06442939fdf2006516e7e75b73c89
2026-12-03 15:38:41 UTC  CROP  X02 X02_c01.jpg scan_box=590,322,840,407 size=700x238 on=page.jpg
2026-12-03 15:38:41 UTC  CROP  X03 X03_c01.jpg scan_box=170,1311,237,1368 size=700x596 on=G02
2026-12-03 15:38:42 UTC  CROP  P11 P11_c01.jpg scan_box=586,1885,698,1960 size=700x469 on=G03
2026-12-03 15:41:57 UTC  APPLY  places=1 changed=4 page_sha256=d6681ebc9c9d1d4d3ef9cc0c0f2921172aaef041094136be78cba5ba8de89b22 answers_sha256=5884bd60d9e2e946e891d09320129b2da0ff1bae512cc70d4668b7a1b09bef99 unknown_commands=0
2026-12-03 15:41:57 UTC  DONE  all conditions hold
2026-12-03 15:42:30 UTC  DONE  all conditions hold
```
