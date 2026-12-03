# How the run worked: Q46_12_46_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_12_46_027

Page: cote 46, scan 27. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:12:21 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=3
2026-12-03 17:12:55 UTC  CROP  P01 P01_c01.jpg scan_box=817,418,945,493 size=700x410
2026-12-03 17:12:56 UTC  CROP  P01 P01_c02.jpg scan_box=955,278,1040,352 size=700x609
2026-12-03 17:12:56 UTC  CROP  P02 P02_c01.jpg scan_box=1140,522,1503,606 size=700x162
2026-12-03 17:12:56 UTC  CROP  P03 P03_c01.jpg scan_box=182,613,296,704 size=700x559
2026-12-03 17:13:34 UTC  READINGS  places=3 letters=6 seen_sha256=c48274486fbc087d2d98c1b89608ee0a51ea40395ca5ad99f5a2c55353c11213
2026-12-03 17:13:59 UTC  CROP  P01 P01_c03.jpg scan_box=750,704,1273,1100 size=700x530 on=page.jpg
2026-12-03 17:14:19 UTC  APPLY  places=3 changed=0 page_sha256=eae1c96293015722515dfa42041e035622759e1b8fa3cb5fa175cae058304be1 answers_sha256=fce9167794728bebd05a1f22af9d91b2b26b758a2af9a3044b13c7302800564d unknown_commands=0
2026-12-03 17:14:19 UTC  DONE  all conditions hold
2026-12-03 17:18:05 UTC  DONE  all conditions hold
```
