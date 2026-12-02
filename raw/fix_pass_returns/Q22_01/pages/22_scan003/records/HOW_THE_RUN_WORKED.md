# How the run worked: Q22_01_22_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_01_22_003

Page: cote 22, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 2 |

| decided by | places |
|---|---|
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:30:31 UTC  PLACES  places=2 pictures=8 his=0 placed_by_map=22
2026-12-02 12:31:01 UTC  CROP  P23 P23_c01.jpg scan_box=1427,912,1652,1028 size=700x361
2026-12-02 12:31:01 UTC  CROP  P24 P24_c01.jpg scan_box=1415,1523,1714,1844 size=652x700
2026-12-02 12:31:02 UTC  CROP  P04 P04_c01.jpg scan_box=840,572,964,620 size=700x271
2026-12-02 12:31:33 UTC  READINGS  places=2 letters=3 seen_sha256=c12abf57154f1dde05750eb677ba5a8389235c1b434bbc0256a03bd706ae3868
2026-12-02 12:32:23 UTC  CROP  X01 X01_c01.jpg scan_box=1060,721,1319,781 size=700x162 on=G03
2026-12-02 12:33:01 UTC  APPLY  places=2 changed=3 page_sha256=30333e3812562332f4e91fd93e3af9fb8e786aac6363effaf3f7e2fc9a1fab04 answers_sha256=51451ff1610d7795b7ae3937c6e720a56313c7cdc02d5d5f06cfcd0bca7a3a3f unknown_commands=2
2026-12-02 12:33:01 UTC  DONE  all conditions hold
2026-12-02 12:33:52 UTC  APPLY  places=2 changed=3 page_sha256=d13c6ae9441920f184a181a9992042d3524d66dc093d9a14f5eba75deecac349 answers_sha256=c217357bf2b7ee351b027b08164066bb34a2b5ecd56b0b40a04b7e194ca371b0 unknown_commands=0
2026-12-02 12:33:52 UTC  DONE  all conditions hold
2026-12-02 12:59:33 UTC  DONE  all conditions hold
```
