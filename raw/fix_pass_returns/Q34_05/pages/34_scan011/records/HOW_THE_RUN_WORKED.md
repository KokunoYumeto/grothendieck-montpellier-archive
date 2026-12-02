# How the run worked: Q34_05_34_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_05_34_011

Page: cote 34, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:17:34 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=12
2026-12-02 12:18:09 UTC  CROP  P01 P01_c01.jpg scan_box=257,162,384,217 size=700x303
2026-12-02 12:18:09 UTC  CROP  P02 P02_c01.jpg scan_box=255,216,859,311 size=700x110
2026-12-02 12:18:10 UTC  CROP  P06 P06_c01.jpg scan_box=1188,418,1567,511 size=700x172
2026-12-02 12:18:10 UTC  CROP  P11 P11_c01.jpg scan_box=254,1233,347,1307 size=700x557
2026-12-02 12:18:40 UTC  READINGS  places=4 letters=8 seen_sha256=e454e95570edcdb14b1eb85dba692de4f8708a00cb06530d1f052d6789d4414d
2026-12-02 12:19:21 UTC  CROP  P06 P06_c02.jpg scan_box=257,529,746,600 size=700x102
2026-12-02 12:20:20 UTC  APPLY  places=4 changed=1 page_sha256=f25d64048af10c1ef3b47f9ef9cf53f907c46ea8af95f122b23da3637ab0c41b answers_sha256=5d1c3a97d78c081436ec5eccfbc43e003bc91cca88f566865ddf4163bb63dc58 unknown_commands=0
2026-12-02 12:20:20 UTC  DONE  all conditions hold
2026-12-02 12:52:14 UTC  DONE  all conditions hold
```
