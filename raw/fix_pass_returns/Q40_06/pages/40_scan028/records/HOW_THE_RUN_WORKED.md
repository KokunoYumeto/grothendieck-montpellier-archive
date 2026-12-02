# How the run worked: Q40_06_40_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_06_40_028

Page: cote 40, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 13:09:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:02:19 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=5
2026-12-02 13:03:09 UTC  CROP  P01 P01_c01.jpg scan_box=804,246,954,341 size=700x443
2026-12-02 13:03:10 UTC  CROP  P03 P03_c01.jpg scan_box=891,485,1052,584 size=700x430
2026-12-02 13:03:10 UTC  CROP  P04 P04_c01.jpg scan_box=508,723,711,817 size=700x324
2026-12-02 13:03:10 UTC  CROP  P04 P04_c02.jpg scan_box=738,730,891,822 size=700x421
2026-12-02 13:03:10 UTC  CROP  P05 P05_c01.jpg scan_box=1395,697,1577,775 size=700x300
2026-12-02 13:04:15 UTC  READINGS  places=4 letters=8 seen_sha256=37e6d1433e80d466f4e44a73d8b7984e059b58dacaddf7604c9a4f9a9698283a
2026-12-02 13:06:03 UTC  CROP  X01 X01_c01.jpg scan_box=1027,75,1542,187 size=700x152 on=page.jpg
2026-12-02 13:08:04 UTC  APPLY  places=4 changed=3 page_sha256=5b8e8788bef0d6d304168eba613ada30d66dd8db314b9e22a968f03cd0e6425c answers_sha256=90315e1437efebbacde9d99908d34b7c19e2ef9eca563c2d9e92b40190801dcd unknown_commands=0
2026-12-02 13:08:04 UTC  DONE  all conditions hold
2026-12-02 13:09:11 UTC  DONE  all conditions hold
```
