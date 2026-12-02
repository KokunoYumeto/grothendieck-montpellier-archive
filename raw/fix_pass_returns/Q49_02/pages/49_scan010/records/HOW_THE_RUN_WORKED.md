# How the run worked: Q49_02_49_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q49_02_49_010

Page: cote 49, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |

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
2026-12-02 09:21:29 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 09:21:56 UTC  CROP  P01 P01_c01.jpg scan_box=214,94,286,146 size=700x506
2026-12-02 09:22:23 UTC  READINGS  places=1 letters=2 seen_sha256=f205f830ac3da50f718f37df9ff01668f28cf01acaa29919fe152bd846f5611e
2026-12-02 09:23:33 UTC  APPLY  places=1 changed=1 page_sha256=44eeec5a147cc42fba9ca92469575cd54bb99968a1678160b25cbf7947818353 answers_sha256=ca9eb6144ad3de6505144e65d3d7dda06009ef48a9f1b6e512aeaf4c8183685e unknown_commands=0
2026-12-02 09:23:33 UTC  DONE  all conditions hold
2026-12-02 09:24:34 UTC  DONE  all conditions hold
```
