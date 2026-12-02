# How the run worked: Q63s_01_63_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63s_01_63_027

Page: cote 63, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 16:01:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:38 UTC  PLACES  places=3 pictures=5 his=0 placed_by_map=49
2026-12-02 15:50:24 UTC  CROP  P18 P18_c01.jpg scan_box=488,611,634,679 size=700x326
2026-12-02 15:50:24 UTC  CROP  P19 P19_c01.jpg scan_box=962,611,1169,690 size=700x267
2026-12-02 15:50:24 UTC  CROP  P20 P20_c01.jpg scan_box=1539,597,1598,722 size=330x700
2026-12-02 15:50:24 UTC  CROP  P17 P17_c01.jpg scan_box=1385,516,1464,629 size=489x700
2026-12-02 15:50:24 UTC  CROP  P21 P21_c01.jpg scan_box=491,703,634,768 size=700x318
2026-12-02 15:50:46 UTC  READINGS  places=3 letters=6 seen_sha256=da9d482bddf564e9a1c396d82f47fe8738af4083dba8b5346b6bc1e0774d9d94
2026-12-02 15:51:27 UTC  APPLY  places=3 changed=0 page_sha256=52e9d33a0f184e0b3ff730ce70db3fec494984fc8fbbe92e25c05d768ec57901 answers_sha256=52cb115aa2361b3911edc654577e6ebd83bb6e76f6f63e90ed2256ecd16fe5ad unknown_commands=0
2026-12-02 15:51:27 UTC  DONE  all conditions hold
2026-12-02 16:01:49 UTC  DONE  all conditions hold
```
