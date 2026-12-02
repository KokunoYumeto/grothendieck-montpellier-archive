# How the run worked: Q10s_10_10_146

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_10_10_146

Page: cote 10, scan 146. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:00 UTC.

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
| a letter | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:48:11 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 15:48:29 UTC  CROP  X01 X01_c01.jpg scan_box=876,147,976,221 size=700x518 on=G01
2026-12-02 15:48:29 UTC  CROP  P01 P01_c01.jpg scan_box=508,145,633,227 size=700x459 on=G01
2026-12-02 15:48:30 UTC  CROP  P01 P01_c02.jpg scan_box=1064,149,1181,227 size=700x467 on=G01
2026-12-02 15:49:14 UTC  READINGS  places=1 letters=2 seen_sha256=9ea3396467e2d0321cb0dc630e6ec3e5f006d368b3b98ee1e703ea66082e5f8a
2026-12-02 15:49:33 UTC  APPLY  places=1 changed=1 page_sha256=b48f37d6d8f1bba5be59f0195c4ec1a145719b095ac5bc689e1b5174741aec5e answers_sha256=14b9ab823c148e7dde6e7622f3ee2e7fe8baa51d1636aa0802a481c26bf575cf unknown_commands=0
2026-12-02 15:49:33 UTC  DONE  all conditions hold
2026-12-02 16:03:00 UTC  DONE  all conditions hold
```
