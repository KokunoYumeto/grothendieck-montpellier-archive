# How the run worked: Q106_02_106_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q106_02_106_013

Page: cote 106, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| open | 2 |

| decided by | places |
|---|---|
| STROKE | 2 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:37:47 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=3
2026-12-02 11:38:29 UTC  CROP  P01 P01_c01.jpg scan_box=1704,2325,2017,2694 size=594x700 on=page.jpg
2026-12-02 11:38:30 UTC  CROP  P02 P02_c01.jpg scan_box=1486,2689,1804,2923 size=700x515 on=page.jpg
2026-12-02 11:38:30 UTC  CROP  P03 P03_c01.jpg scan_box=411,2568,832,2806 size=700x396
2026-12-02 11:39:16 UTC  CROP  X01 X01_c01.jpg scan_box=1710,2346,2001,2694 size=585x700 on=page.jpg
2026-12-02 11:39:39 UTC  READINGS  places=2 letters=2 seen_sha256=204c066aff129a20ee7aff5ea9c390c5c039da190ea40a9fd05ed3d899c71820
2026-12-02 11:40:32 UTC  APPLY  places=2 changed=3 page_sha256=569fa6682ed27b4e1b054c609b6ac6e802d5cf12ae73db7acc0ddd0ae4f27046 answers_sha256=ed96da4fa9cc6254776e51ccecc1f7ab011f5854c11baea6233ca2b9492183aa unknown_commands=0
2026-12-02 11:40:32 UTC  DONE  all conditions hold
2026-12-02 12:08:36 UTC  DONE  all conditions hold
```
