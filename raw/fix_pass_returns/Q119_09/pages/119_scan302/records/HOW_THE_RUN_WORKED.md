# How the run worked: Q119_09_119_302

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_09_119_302

Page: cote 119, scan 302. Written by tools/done.py from out/progress.log, 2026-12-03 08:22:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 0 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| a letter | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:15:06 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-03 08:15:36 UTC  READINGS  places=1 letters=2 seen_sha256=040a0415cb976688631ad9d58c64946a314d3405b56766fbe0d3ca302ef117e6
2026-12-03 08:15:57 UTC  CROP  X01 X01_c01.jpg scan_box=528,487,1057,552 size=700x86 on=page.jpg
2026-12-03 08:15:57 UTC  CROP  X02 X02_c01.jpg scan_box=820,899,1129,967 size=700x154 on=page.jpg
2026-12-03 08:16:15 UTC  APPLY  places=1 changed=0 page_sha256=a91d3b476a1f43d6855ee4a7f65a530b7cd7582cd35266d44ebdc0465a6d6778 answers_sha256=eaa866bc82490e96f9c8e7ca1cfec684c7e4f35bd9b00af2011582c0ab1f0fe3 unknown_commands=0
2026-12-03 08:16:15 UTC  DONE  all conditions hold
2026-12-03 08:22:54 UTC  DONE  all conditions hold
```
