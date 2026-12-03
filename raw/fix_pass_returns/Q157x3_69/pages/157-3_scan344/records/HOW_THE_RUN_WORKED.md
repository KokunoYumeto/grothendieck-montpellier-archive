# How the run worked: Q157x3_69_157-3_344

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_69_157-3_344

Page: cote 157-3, scan 344. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 2 |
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

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:36 UTC  PLACES  places=1 pictures=11 his=0 placed_by_map=42
2026-12-03 15:48:58 UTC  CROP  P39 P39_c01.jpg scan_box=1315,1876,1373,1924 size=700x579
2026-12-03 15:49:07 UTC  READINGS  places=1 letters=1 seen_sha256=660ec03d4e7e0e95661105bbcd3211ac24c3b61a2bf861be6a14157ceae384df
2026-12-03 15:49:32 UTC  CROP  X01 X01_c01.jpg scan_box=291,1643,467,1687 size=700x175 on=page.jpg
2026-12-03 15:49:32 UTC  CROP  X01 X01_c02.jpg scan_box=817,1679,1061,1723 size=700x126 on=page.jpg
2026-12-03 15:49:48 UTC  APPLY  places=1 changed=1 page_sha256=6e1ac438cb9171e8654a93717ec0141bf21f44955967654ab46263502b8ab90c answers_sha256=b0100fad5d30835535bd07d79b2dcf231bf3bea2a730382f702cfca7623c1f36 unknown_commands=0
2026-12-03 15:49:48 UTC  DONE  all conditions hold
```
