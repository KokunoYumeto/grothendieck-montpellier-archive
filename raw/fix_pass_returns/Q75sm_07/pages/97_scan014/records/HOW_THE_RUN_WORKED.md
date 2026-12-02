# How the run worked: Q75sm_07_97_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q75sm_07_97_014

Page: cote 97, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 15:55:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:51:49 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=28
2026-12-02 15:53:25 UTC  CROP  P01 P01_c01.jpg scan_box=495,152,699,239 size=700x299
2026-12-02 15:53:25 UTC  CROP  P07 P07_c01.jpg scan_box=972,783,1197,879 size=700x299
2026-12-02 15:53:25 UTC  CROP  P07 P07_c02.jpg scan_box=449,712,779,807 size=700x202
2026-12-02 15:53:26 UTC  CROP  P07 P07_c03.jpg scan_box=444,447,971,642 size=700x259
2026-12-02 15:53:26 UTC  CROP  P16 P16_c01.jpg scan_box=1026,1359,1315,1513 size=700x373
2026-12-02 15:53:26 UTC  CROP  P18 P18_c01.jpg scan_box=1422,1515,1652,1572 size=700x173
2026-12-02 15:53:26 UTC  CROP  P23 P23_c01.jpg scan_box=630,1639,863,1714 size=700x225
2026-12-02 15:53:26 UTC  CROP  P24 P24_c01.jpg scan_box=1450,1649,1608,1722 size=700x323
2026-12-02 15:53:26 UTC  CROP  P26 P26_c01.jpg scan_box=522,1790,888,1870 size=700x153
2026-12-02 15:53:27 UTC  CROP  P28 P28_c01.jpg scan_box=1506,1941,1663,2008 size=700x299
2026-12-02 15:53:27 UTC  CROP  P29 P29_c01.jpg scan_box=72,316,149,393 size=700x700
2026-12-02 15:54:23 UTC  READINGS  places=9 letters=10 seen_sha256=ec7d2a304c3f7dbe1e0864f7b77a8d9f55d0822829c1205ea55f5338b968af6d
2026-12-02 15:55:50 UTC  APPLY  places=9 changed=3 page_sha256=706f9cc42dada5d55c1270458db28882fa77d789dc4cdc74ca0b64f2803ea707 answers_sha256=99a4d7ed6903987a65d619a7bca34abe296a6a804a58eb558088ec4ff6eb25e5 unknown_commands=1
2026-12-02 15:55:50 UTC  DONE  all conditions hold
```
