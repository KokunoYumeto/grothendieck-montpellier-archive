# How the run worked: Q119_06_119_271

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_06_119_271

Page: cote 119, scan 271. Written by tools/done.py from out/progress.log, 2026-12-03 08:12:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 4 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:08:20 UTC  PLACES  places=4 pictures=6 his=0 placed_by_map=21
2026-12-03 08:09:15 UTC  CROP  P01 P01_c01.jpg scan_box=1414,279,1574,324 size=700x197
2026-12-03 08:09:16 UTC  CROP  P12 P12_c01.jpg scan_box=270,1036,387,1083 size=700x281
2026-12-03 08:10:23 UTC  READINGS  places=4 letters=8 seen_sha256=64b15a30a997bfed12da6e513838b38bf41cac0562289ccea6926e05a7d07d3f
2026-12-03 08:11:06 UTC  CROP  X01 X01_c01.jpg scan_box=644,582,843,628 size=700x162 on=G02
2026-12-03 08:12:47 UTC  APPLY  places=4 changed=0 page_sha256=c06c0f67e68c2de863b59b4a9e3a8719cfb8371622ba232a38161652c55404ab answers_sha256=3e4e51295a9b1419be7b02c313f12acac249e3f6dd844e94ecefcfb2671ff6bd unknown_commands=0
2026-12-03 08:12:48 UTC  DONE  all conditions hold
```
