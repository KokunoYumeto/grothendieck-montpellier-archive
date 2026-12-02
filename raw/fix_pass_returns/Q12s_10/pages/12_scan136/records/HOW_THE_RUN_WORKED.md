# How the run worked: Q12s_10_12_136

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_10_12_136

Page: cote 12, scan 136. Written by tools/done.py from out/progress.log, 2026-12-02 15:47:49 UTC.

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
| STROKE | 1 |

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
2026-12-02 15:44:26 UTC  PLACES  places=1 pictures=6 his=0 placed_by_map=35
2026-12-02 15:45:11 UTC  CROP  P33 P33_c01.jpg scan_box=323,1996,410,2049 size=700x426
2026-12-02 15:45:39 UTC  READINGS  places=1 letters=1 seen_sha256=a304ad59b059848da9a9d7636f571711f5f4baaa5b3f1ced14085511c9902218
2026-12-02 15:46:27 UTC  CROP  X01 X01_c01.jpg scan_box=1170,289,1624,369 size=700x123 on=page.jpg
2026-12-02 15:46:27 UTC  CROP  X01 X01_c02.jpg scan_box=198,365,721,442 size=700x103 on=page.jpg
2026-12-02 15:47:49 UTC  APPLY  places=1 changed=1 page_sha256=eb4ed40b83021ec9c7bcb3e160b5ec260430ac4fbb6766d5aab7e6724e656d00 answers_sha256=590b839c24848d394a78a55336b6643c39c164b2844fbe64dbd0a449a5d77c9e unknown_commands=0
2026-12-02 15:47:49 UTC  DONE  all conditions hold
```
