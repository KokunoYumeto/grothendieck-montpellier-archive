# How the run worked: Q134x2_04_134-2_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_04_134-2_056

Page: cote 134-2, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 19:44:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |

| decided by | places |
|---|---|
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:43:35 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=2
2026-12-02 19:43:57 UTC  CROP  P01 P01_c01.jpg scan_box=223,152,689,209 size=700x86
2026-12-02 19:43:57 UTC  CROP  P01 P01_c02.jpg scan_box=786,31,946,132 size=700x442 on=page.jpg
2026-12-02 19:43:58 UTC  CROP  P02 P02_c01.jpg scan_box=1431,300,1536,355 size=700x367
2026-12-02 19:43:59 UTC  CROP  P02 P02_c02.jpg scan_box=217,371,315,422 size=700x364
2026-12-02 19:44:19 UTC  READINGS  places=2 letters=4 seen_sha256=767cb8a8f83f19529824afddff33661f5d5432088225c677c036561604ee64ff
2026-12-02 19:44:54 UTC  APPLY  places=2 changed=1 page_sha256=c53280ed9217b11f7bea8b409399cad9249c45a9a6827409504d3cc41a92a593 answers_sha256=4669cd643837632a98cdc07e348756542a8a243b1bf8a3dc73b7dd0cb9771713 unknown_commands=0
2026-12-02 19:44:55 UTC  DONE  all conditions hold
```
