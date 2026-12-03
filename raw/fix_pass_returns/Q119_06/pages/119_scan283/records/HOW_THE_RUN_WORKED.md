# How the run worked: Q119_06_119_283

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_06_119_283

Page: cote 119, scan 283. Written by tools/done.py from out/progress.log, 2026-12-03 08:35:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:24:05 UTC  PLACES  places=1 pictures=9 his=0 placed_by_map=23
2026-12-03 08:25:27 UTC  CROP  P01 P01_c01.jpg scan_box=376,31,853,229 size=700x291
2026-12-03 08:26:17 UTC  READINGS  places=1 letters=1 seen_sha256=a00e7cd52979fa25f4415fa4e15d8f12188ca7a8147448d5fd284a6fd44e4e42
2026-12-03 08:27:37 UTC  CROP  P01 P01_c02.jpg scan_box=524,95,706,142 size=700x181
2026-12-03 08:27:38 UTC  CROP  X01 X01_c01.jpg scan_box=195,1800,641,1842 size=700x66 on=G07
2026-12-03 08:30:23 UTC  APPLY  places=1 changed=1 page_sha256=484837000b8e6bece27575de0d90d3697017078114ae2ed8fe724d770bcff804 answers_sha256=aa154510edd3c1e4187fc3e324534becb670e182ff7c376b7e53e6cd257ab5b2 unknown_commands=0
2026-12-03 08:30:24 UTC  DONE  all conditions hold
2026-12-03 08:35:06 UTC  DONE  all conditions hold
```
