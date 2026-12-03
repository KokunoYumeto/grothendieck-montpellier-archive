# How the run worked: Q25_25_25_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_25_25_118

Page: cote 25, scan 118. Written by tools/done.py from out/progress.log, 2026-12-03 18:42:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 2 |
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
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:39:10 UTC  PLACES  places=2 pictures=6 his=0 placed_by_map=23
2026-12-03 18:39:36 UTC  PLACES  places=2 pictures=6 his=0 placed_by_map=23
2026-12-03 18:39:55 UTC  CROP  P01 P01_c01.jpg scan_box=426,598,544,691 size=700x552
2026-12-03 18:39:56 UTC  CROP  P24 P24_c01.jpg scan_box=7,1920,198,2138 size=613x700 on=page.jpg
2026-12-03 18:40:12 UTC  READINGS  places=2 letters=2 seen_sha256=a16361755af11f04c4933d9c742bd04c66c4ef80f2350bfaa1438c04d33dbd08
2026-12-03 18:40:56 UTC  CROP  X01 X01_c01.jpg scan_box=846,179,1250,248 size=700x120 on=page.jpg
2026-12-03 18:40:56 UTC  CROP  X02 X02_c01.jpg scan_box=1498,179,1685,518 size=386x700 on=page.jpg
2026-12-03 18:42:40 UTC  APPLY  places=2 changed=3 page_sha256=0db240e89720ef6711f8be9d380eeadc31bd8e035d0028355da471396585d748 answers_sha256=f46a2dc612c6bd9a9a0d3d9dcdb5ad7703f3a0113bed1a7b58f7a7c90cec09f7 unknown_commands=0
2026-12-03 18:42:41 UTC  DONE  all conditions hold
```
