# How the run worked: Q93_17_93_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_17_93_013

Page: cote 93, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 08:37:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |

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
2026-12-03 08:31:06 UTC  PLACES  places=1 pictures=5 his=0 placed_by_map=12
2026-12-03 08:32:01 UTC  CROP  P12 P12_c01.jpg scan_box=549,1669,660,1745 size=700x479
2026-12-03 08:32:01 UTC  CROP  P12 P12_c02.jpg scan_box=799,1769,957,1848 size=700x350
2026-12-03 08:32:01 UTC  CROP  P12 P12_c03.jpg scan_box=1042,1870,1193,1942 size=700x334
2026-12-03 08:32:18 UTC  READINGS  places=1 letters=1 seen_sha256=bd3be24c91976290e50ade699bf61f773a0d9dae91fb0b40a8af649ddba6b1d4
2026-12-03 08:33:06 UTC  CROP  P12 P12_c04.jpg scan_box=602,1685,768,1743 size=700x245
2026-12-03 08:33:38 UTC  APPLY  places=1 changed=1 page_sha256=a9527fedb9d45cc1b5e28437e9d55c5e89a38cf83e896997cd68768bb2e591a9 answers_sha256=6fd0d8c9eb6cb5477f9e7ecd5cf97606bf412024c2c699a8e3e547d985112ac6 unknown_commands=0
2026-12-03 08:33:39 UTC  DONE  all conditions hold
2026-12-03 08:37:41 UTC  DONE  all conditions hold
```
