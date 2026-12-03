# How the run worked: Q29_19_29_130

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_19_29_130

Page: cote 29, scan 130. Written by tools/done.py from out/progress.log, 2026-12-03 14:53:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:52:38 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=8
2026-12-03 14:53:04 UTC  CROP  P01 P01_c01.jpg scan_box=1534,190,1596,243 size=700x598
2026-12-03 14:53:05 UTC  CROP  P02 P02_c01.jpg scan_box=493,397,714,451 size=700x171
2026-12-03 14:53:05 UTC  CROP  P04 P04_c01.jpg scan_box=592,560,842,616 size=700x157
2026-12-03 14:53:06 UTC  CROP  P05 P05_c01.jpg scan_box=884,616,1025,661 size=700x223
2026-12-03 14:53:21 UTC  READINGS  places=4 letters=8 seen_sha256=24cbd63998095722f7ae89a8e08bf022ebc6d77ccac0f3aa7fff6b13c4cc0b5e
2026-12-03 14:53:50 UTC  APPLY  places=4 changed=3 page_sha256=5f6151313aabc276749fc0ef9dfebea956321f83309e2fd58b9a7b37c9308b71 answers_sha256=a99bbc121cb6c817e0229305f6ef7de18b67ad46ad890d3d9a0bcb9e5539f592 unknown_commands=0
2026-12-03 14:53:50 UTC  DONE  all conditions hold
```
