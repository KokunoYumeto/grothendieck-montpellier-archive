# How the run worked: Q154_01_154_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_01_154_049

Page: cote 154, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 08:54:47 UTC.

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
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:41:43 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 08:42:27 UTC  CROP  P01 P01_c01.jpg scan_box=483,418,1023,508 size=700x117
2026-12-02 08:42:28 UTC  CROP  P01 P01_c02.jpg scan_box=745,533,1125,646 size=700x208
2026-12-02 08:42:28 UTC  CROP  P01 P01_c03.jpg scan_box=150,1960,864,2131 size=700x168
2026-12-02 08:42:57 UTC  READINGS  places=1 letters=2 seen_sha256=ca8c2f9b6ef5fc51e75b526fb8278dcc2aac7f176f85b5f3ee6e258bd79e727d
2026-12-02 08:44:26 UTC  APPLY  places=1 changed=1 page_sha256=a6049d2fec06f080816632800919d86263194cd27c3d8e58a5e94cf13a82a2da answers_sha256=32be28d7bb32b7007e47f86ae97304fbd6b76d90c83fa1618e41d3c083c7b1fd unknown_commands=0
2026-12-02 08:44:27 UTC  DONE  all conditions hold
2026-12-02 08:54:47 UTC  DONE  all conditions hold
```
