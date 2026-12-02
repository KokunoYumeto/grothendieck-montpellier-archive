# How the run worked: Q63s_01_63_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63s_01_63_029

Page: cote 63, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 16:01:49 UTC.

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
| a letter | 2 |

| decided by | places |
|---|---|
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:08 UTC  PLACES  places=2 pictures=6 his=0 placed_by_map=16
2026-12-02 15:54:35 UTC  CROP  P01 P01_c01.jpg scan_box=883,338,983,421 size=700x581
2026-12-02 15:54:35 UTC  CROP  P15 P15_c01.jpg scan_box=424,1894,757,1961 size=700x141
2026-12-02 15:54:35 UTC  CROP  P16 P16_c01.jpg scan_box=1091,1823,1515,1891 size=700x112 on=G06
2026-12-02 15:54:35 UTC  CROP  X01 X01_c01.jpg scan_box=323,1547,462,1613 size=700x332 on=G05
2026-12-02 15:54:57 UTC  READINGS  places=2 letters=4 seen_sha256=3e8415be8419af574863ee43b47808877d713513c9077c0fadecb23373315acf
2026-12-02 15:56:12 UTC  APPLY  places=2 changed=0 page_sha256=27961e3750d03ab4514d7ea60425c2edce5dca4bd76b0981dd12c6e52d1a5969 answers_sha256=86fff1283a920333958eaf0f9f098eb8333597bafc88f488455c0052391c28ea unknown_commands=0
2026-12-02 15:56:12 UTC  DONE  all conditions hold
2026-12-02 16:01:49 UTC  DONE  all conditions hold
```
