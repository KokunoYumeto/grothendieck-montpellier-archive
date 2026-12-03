# How the run worked: Q157x5_20_157-5_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_20_157-5_104

Page: cote 157-5, scan 104. Written by tools/done.py from out/progress.log, 2026-12-03 18:36:10 UTC.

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
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:29:42 UTC  PLACES  places=3 pictures=3 his=0 placed_by_map=14
2026-12-03 18:30:43 UTC  CROP  P04 P04_c01.jpg scan_box=1209,565,1673,719 size=700x232
2026-12-03 18:30:43 UTC  CROP  P05 P05_c01.jpg scan_box=838,935,1083,1032 size=700x277
2026-12-03 18:30:43 UTC  CROP  P09 P09_c01.jpg scan_box=550,1501,902,1616 size=700x229
2026-12-03 18:30:43 UTC  CROP  X01 X01_c01.jpg scan_box=650,313,908,379 size=700x179 on=G01
2026-12-03 18:31:41 UTC  CROP  P04 P04_c02.jpg scan_box=1038,797,1250,891 size=700x310
2026-12-03 18:32:00 UTC  READINGS  places=3 letters=3 seen_sha256=6c8b98fe5f8999421c44434fd1a04d80e4ea8c976c9c2e5421bd76933b83cab9
2026-12-03 18:35:41 UTC  APPLY  places=3 changed=4 page_sha256=6a33c8742f1745668205e8a22382b690ee38ef35fd5e81e83615c2d65de39647 answers_sha256=3a14f6eecff0cd5083702e781b5de59d974c72b2d95fd4f61425c046fd14100f unknown_commands=0
2026-12-03 18:35:41 UTC  DONE  all conditions hold
2026-12-03 18:36:10 UTC  DONE  all conditions hold
```
