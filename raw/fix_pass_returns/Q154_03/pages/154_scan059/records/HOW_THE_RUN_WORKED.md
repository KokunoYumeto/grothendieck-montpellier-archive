# How the run worked: Q154_03_154_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_03_154_059

Page: cote 154, scan 59. Written by tools/done.py from out/progress.log, 2026-12-03 08:48:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:40:54 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=1
2026-12-03 08:41:41 UTC  CROP  P01 P01_c01.jpg scan_box=657,807,1413,1009 size=700x187 on=G01
2026-12-03 08:41:42 UTC  CROP  P01 P01_c02.jpg scan_box=2410,1148,2991,2217 size=380x700 on=G01
2026-12-03 08:41:42 UTC  CROP  P02 P02_c01.jpg scan_box=1818,1145,2470,1525 size=700x408 on=G01
2026-12-03 08:42:32 UTC  READINGS  places=2 letters=3 seen_sha256=cc05eadcc05d4b7c3c0b6cc8cd63c72850336a0e650b4801555c13c0c6d241cb
2026-12-03 08:43:41 UTC  CROP  P01 P01_c03.jpg scan_box=991,459,1717,785 size=700x314 on=G01
2026-12-03 08:46:09 UTC  APPLY-STOPPED  rows P01 and P02 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:48:04 UTC  APPLY  places=2 changed=2 page_sha256=7b0607f8bfcf9b562bb7f4ab22fe7c94888db9f861001360194c062dbc0b9402 answers_sha256=b7eb936fc964ea10409bd999f1e2f484e9e1f713526dbd2ec333169eebc0727f unknown_commands=0
2026-12-03 08:48:04 UTC  DONE  all conditions hold
```
