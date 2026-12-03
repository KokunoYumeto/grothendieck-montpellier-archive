# How the run worked: Q119_11_119_312

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_11_119_312

Page: cote 119, scan 312. Written by tools/done.py from out/progress.log, 2026-12-03 08:20:19 UTC.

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
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:08:02 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-03 08:09:15 UTC  CROP  P01 P01_c01.jpg scan_box=1201,1538,1677,1579 size=700x60
2026-12-03 08:09:15 UTC  CROP  P01 P01_c02.jpg scan_box=364,1582,989,1650 size=700x76
2026-12-03 08:09:15 UTC  CROP  P01 P01_c03.jpg scan_box=966,1583,1645,1628 size=700x46
2026-12-03 08:09:42 UTC  READINGS  places=1 letters=2 seen_sha256=8a69d7f34a1b745ed73704d0b57f55982477b4811368a787912175ad082e3c9c
2026-12-03 08:11:44 UTC  APPLY  places=1 changed=1 page_sha256=53825cdcf1139beed45550507b6981a456106f9056d63db660c26eaddd89c659 answers_sha256=46dfcf465c92edab4149e91c6b7b48891343a1bc2b21856f42db25abbe8fb36d unknown_commands=0
2026-12-03 08:11:44 UTC  DONE  all conditions hold
2026-12-03 08:20:19 UTC  DONE  all conditions hold
```
