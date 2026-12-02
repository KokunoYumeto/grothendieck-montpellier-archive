# How the run worked: Q91_16_91_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_16_91_116

Page: cote 91, scan 116. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 2 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:48:53 UTC  PLACES  places=3 pictures=2 his=0 placed_by_map=2
2026-12-02 12:49:46 UTC  CROP  P01 P01_c01.jpg scan_box=82,184,199,261 size=700x461 on=G02
2026-12-02 12:49:46 UTC  CROP  P02 P02_c01.jpg scan_box=1151,1626,1669,1749 size=700x166
2026-12-02 12:49:47 UTC  CROP  P05 P05_c01.jpg scan_box=128,1577,201,1658 size=631x700 on=G02
2026-12-02 12:50:52 UTC  CROP  P02 P02_c02.jpg scan_box=1246,335,1453,440 size=700x355
2026-12-02 12:51:49 UTC  READINGS  places=3 letters=6 seen_sha256=6ffd97c7348594784ccbf73ebdaeb873017f4f8553db2a1be2d62d3b1d5fc51a
2026-12-02 12:53:21 UTC  APPLY  places=3 changed=3 page_sha256=2d911d2883a5ea40ba87f2acebbe3aff4c02d24ba047b54a8bf081563ea76fbd answers_sha256=3453bb52aafb473bf61e61fb853a5044ab1d0112b3afa41aaac38d3cd4ca46aa unknown_commands=0
2026-12-02 12:53:21 UTC  DONE  all conditions hold
2026-12-02 13:23:01 UTC  DONE  all conditions hold
```
