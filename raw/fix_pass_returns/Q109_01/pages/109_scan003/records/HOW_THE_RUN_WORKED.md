# How the run worked: Q109_01_109_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q109_01_109_003

Page: cote 109, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 19:32:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:30:18 UTC  PLACES  places=6 pictures=1 his=0 placed_by_map=6
2026-12-02 19:30:42 UTC  CROP  P02 P02_c01.jpg scan_box=534,129,638,195 size=700x444
2026-12-02 19:30:42 UTC  CROP  P03 P03_c01.jpg scan_box=1415,119,1578,198 size=700x339
2026-12-02 19:30:43 UTC  CROP  P04 P04_c01.jpg scan_box=461,172,730,250 size=700x203
2026-12-02 19:30:43 UTC  CROP  P05 P05_c01.jpg scan_box=471,288,834,368 size=700x154
2026-12-02 19:31:22 UTC  READINGS  places=6 letters=10 seen_sha256=7dcadb086c5e3815bbe5766410da68e4451164112eec9906e2a1d451652ae8d5
2026-12-02 19:32:15 UTC  CROP  P02 P02_c02.jpg scan_box=733,131,885,235 size=700x479
2026-12-02 19:32:47 UTC  APPLY  places=6 changed=3 page_sha256=1deadd477e822ad85d04a307fcd35e2167c176ee1829c2bebe6749af2765fdaa answers_sha256=f45b9f584858b17ffddc97f854e1f3aa68dbedff57b5d76c43e73012d247392a unknown_commands=0
2026-12-02 19:32:47 UTC  DONE  all conditions hold
```
