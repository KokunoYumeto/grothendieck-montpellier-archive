# How the run worked: Q57_22_57_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_22_57_112

Page: cote 57, scan 112. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:23:26 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=3
2026-12-03 15:24:35 UTC  CROP  P01 P01_c01.jpg scan_box=549,338,832,435 size=700x240
2026-12-03 15:24:35 UTC  CROP  P01 P01_c02.jpg scan_box=1320,342,1573,437 size=700x263
2026-12-03 15:24:35 UTC  CROP  P02 P02_c01.jpg scan_box=690,959,1048,1088 size=700x252
2026-12-03 15:24:36 UTC  CROP  P03 P03_c01.jpg scan_box=839,1742,1244,1845 size=700x178
2026-12-03 15:24:36 UTC  CROP  P04 P04_c01.jpg scan_box=39,207,301,467 size=700x695 on=G01
2026-12-03 15:25:32 UTC  READINGS  places=4 letters=8 seen_sha256=eec71b94537d14a9cc50b6d3e8618eb8ef99b53b606899b26d167098f0897dc0
2026-12-03 15:27:05 UTC  CROP  P01 P01_c03.jpg scan_box=1055,444,1349,539 size=700x226
2026-12-03 15:29:15 UTC  APPLY  places=4 changed=2 page_sha256=add992605f1bfb3fb14b5a0dee4b88b890c88d48543be5bf93fd0279a0fa645a answers_sha256=55bf9d3b0fcc79f09647d46eb3696ced5becfd865580c3ca24640e3e05be7c5a unknown_commands=0
2026-12-03 15:29:15 UTC  DONE  all conditions hold
```
