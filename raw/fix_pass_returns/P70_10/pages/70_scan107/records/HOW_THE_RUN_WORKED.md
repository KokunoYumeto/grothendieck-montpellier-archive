# How the run worked: P70_10_70_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_10_70_107

Page: cote 70, scan 107. Written by tools/done.py from out/progress.log, 2026-12-01 18:39:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:38:20 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=2
2026-12-01 18:38:33 UTC  CROP  P01 P01_c01.jpg scan_box=265,64,555,137 size=700x176
2026-12-01 18:38:34 UTC  CROP  P02 P02_c01.jpg scan_box=1198,60,1311,141 size=700x502
2026-12-01 18:38:43 UTC  READINGS  places=2 letters=4 seen_sha256=5b8bf44aa9065b0db7de5a065d0bd8d41174bb9d542c291c62d9bef67dfcec2c
2026-12-01 18:39:04 UTC  CROP  P01 P01_c02.jpg scan_box=593,46,1082,190 size=700x206
2026-12-01 18:39:21 UTC  APPLY  places=2 changed=2 page_sha256=49a896602d0616bec6c23b6c3d44ec330fa281e8517f0ffc5294b4eb5d12c0cf answers_sha256=3f53f79d3f8dc8652c02a8e292f727e6e6023e9103aa68c28db6f0c5cf385b0c unknown_commands=0
2026-12-01 18:39:22 UTC  DONE  all conditions hold
```
