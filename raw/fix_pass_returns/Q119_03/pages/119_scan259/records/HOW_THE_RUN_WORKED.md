# How the run worked: Q119_03_119_259

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_03_119_259

Page: cote 119, scan 259. Written by tools/done.py from out/progress.log, 2026-12-02 19:45:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:41:05 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=7
2026-12-02 19:41:44 UTC  CROP  P01 P01_c01.jpg scan_box=267,267,405,329 size=700x314
2026-12-02 19:41:45 UTC  CROP  P02 P02_c01.jpg scan_box=1428,268,1568,325 size=700x285
2026-12-02 19:41:46 UTC  CROP  P03 P03_c01.jpg scan_box=808,576,933,630 size=700x302
2026-12-02 19:41:46 UTC  CROP  P07 P07_c01.jpg scan_box=1391,1129,1532,1183 size=700x268
2026-12-02 19:42:09 UTC  READINGS  places=6 letters=12 seen_sha256=65f288bae8ba26c389cad9e244ff6141427c774dc7a4fac20185eb64867e4937
2026-12-02 19:43:33 UTC  CROP  X01 X01_c01.jpg scan_box=414,1610,776,1679 size=700x133 on=page.jpg
2026-12-02 19:43:33 UTC  CROP  P08 P08_c01.jpg scan_box=22,2028,152,2128 size=700x538 on=page.jpg
2026-12-02 19:44:39 UTC  APPLY  places=6 changed=1 page_sha256=87d0b1f9e96d4d42d1d5ee040e900feee45ab94e9265993af1a366be90d23466 answers_sha256=972a801a62f74d4513a5b065c2ea2b08570cf64f2238f9c0be5e2e7950311902 unknown_commands=0
2026-12-02 19:44:39 UTC  DONE  all conditions hold
2026-12-02 19:45:16 UTC  DONE  all conditions hold
```
