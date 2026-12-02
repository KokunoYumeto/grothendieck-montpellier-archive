# How the run worked: Q158_07_158_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_07_158_034

Page: cote 158, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 09:17:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:50 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=16
2026-12-02 08:33:21 UTC  CROP  P03 P03_c01.jpg scan_box=502,378,792,466 size=700x212
2026-12-02 08:33:21 UTC  CROP  P05 P05_c01.jpg scan_box=513,765,683,844 size=700x325
2026-12-02 08:33:21 UTC  CROP  P07 P07_c01.jpg scan_box=1243,838,1492,941 size=700x290
2026-12-02 08:33:21 UTC  CROP  P08 P08_c01.jpg scan_box=911,1360,1298,1462 size=700x184
2026-12-02 08:33:21 UTC  CROP  P09 P09_c01.jpg scan_box=521,1496,620,1583 size=700x615
2026-12-02 08:33:21 UTC  CROP  P10 P10_c01.jpg scan_box=282,1608,614,1775 size=700x352
2026-12-02 08:33:22 UTC  CROP  P11 P11_c01.jpg scan_box=279,1743,493,1856 size=700x370
2026-12-02 08:33:22 UTC  CROP  P14 P14_c01.jpg scan_box=279,1857,565,1963 size=700x259
2026-12-02 08:33:22 UTC  CROP  P16 P16_c01.jpg scan_box=355,2109,729,2308 size=700x372
2026-12-02 08:34:35 UTC  READINGS  places=9 letters=18 seen_sha256=bb27edb302fb4d8e79940d890c0fe2d7677565230648a6926c4233f500844be0
2026-12-02 08:35:59 UTC  APPLY  places=9 changed=1 page_sha256=d057c08125bbf482fdd3724c2b73dd996498eab39f6f244e1e5b747b5c553400 answers_sha256=31b9bf1d707140d62fb63ed41fab40f7ff3c940b8503f4d798b2a2e592061b35 unknown_commands=0
2026-12-02 08:35:59 UTC  DONE  all conditions hold
2026-12-02 09:17:27 UTC  DONE  all conditions hold
```
