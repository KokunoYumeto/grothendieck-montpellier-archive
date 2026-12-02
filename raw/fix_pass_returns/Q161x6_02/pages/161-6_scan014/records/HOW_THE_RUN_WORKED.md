# How the run worked: Q161x6_02_161-6_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_02_161-6_014

Page: cote 161-6, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:56:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:43:34 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 12:45:07 UTC  CROP  P01 P01_c01.jpg scan_box=927,2051,1606,2192 size=700x145
2026-12-02 12:45:07 UTC  CROP  P01 P01_c02.jpg scan_box=611,1033,1262,1526 size=700x530
2026-12-02 12:45:07 UTC  CROP  P01 P01_c03.jpg scan_box=810,352,1495,884 size=700x544
2026-12-02 12:46:52 UTC  READINGS  places=1 letters=2 seen_sha256=c615d03dea4281d75d6c0f9f7ab6d17a8f001c1e770473c8e18f3218f4d327e8
2026-12-02 12:52:37 UTC  APPLY  places=1 changed=1 page_sha256=b5bce5d260cdd2467ab7865e438ccbead0ee95bcb274fedd9c941c273db234f9 answers_sha256=c3e54c9301a0bd683398476dc65d17aa28e1410467807a8d046b6084ebb4cdeb unknown_commands=0
2026-12-02 12:52:37 UTC  DONE  all conditions hold
2026-12-02 12:56:18 UTC  DONE  all conditions hold
```
