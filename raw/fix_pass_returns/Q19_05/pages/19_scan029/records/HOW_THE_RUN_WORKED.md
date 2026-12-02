# How the run worked: Q19_05_19_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_05_19_029

Page: cote 19, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 12:32:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:26:51 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=3
2026-12-02 12:28:00 UTC  CROP  P01 P01_c01.jpg scan_box=1309,57,1595,177 size=700x294
2026-12-02 12:28:00 UTC  CROP  P02 P02_c01.jpg scan_box=1468,168,1600,266 size=700x520
2026-12-02 12:28:00 UTC  CROP  P02 P02_c02.jpg scan_box=638,185,777,276 size=700x458 on=page.jpg
2026-12-02 12:28:01 UTC  CROP  P03 P03_c01.jpg scan_box=638,1865,797,2031 size=670x700 on=page.jpg
2026-12-02 12:28:29 UTC  READINGS  places=3 letters=6 seen_sha256=3a5fe6d1170e3f9532a3900d2200f0a44e2d53467a63a893bedaece48314b38c
2026-12-02 12:30:59 UTC  APPLY  places=3 changed=1 page_sha256=1eedb54c8b9e97e5e5a3c7a01d53bd7fb27a5708427686dde58001936d2ffb52 answers_sha256=a2b18b4101cd73fa7fb67b768a58f34b7fc40816dce07c6baab28a2ed019f760 unknown_commands=0
2026-12-02 12:30:59 UTC  DONE  all conditions hold
2026-12-02 12:32:41 UTC  DONE  all conditions hold
```
