# How the run worked: Q56_03_56_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_03_56_028

Page: cote 56, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 19:54:29 UTC.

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
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:24:04 UTC  PLACES  places=1 pictures=2 his=0 placed_by_map=1
2026-12-02 19:25:25 UTC  CROP  P01 P01_c01.jpg scan_box=220,1368,326,1477 size=681x700
2026-12-02 19:25:26 UTC  CROP  P01 P01_c02.jpg scan_box=279,365,369,467 size=618x700
2026-12-02 19:25:26 UTC  CROP  P02 P02_c01.jpg scan_box=805,2000,1089,2123 size=700x303 on=G01
2026-12-02 19:25:52 UTC  READINGS  places=1 letters=2 seen_sha256=4dde212d5ab2726c0bf81cebf791ea7d2996534de41a4a5fa25bcf01faeaeefc
2026-12-02 19:26:48 UTC  APPLY  places=1 changed=0 page_sha256=827055b547bcfb4cd9b043f7afebee6c8afd075f28359037fb2e2a758d454e23 answers_sha256=4f2be808a0e912d808446912280d3eba6598b2ab5c1f73f18b6c1d1f58636034 unknown_commands=0
2026-12-02 19:26:49 UTC  DONE  all conditions hold
2026-12-02 19:52:45 UTC  APPLY  places=1 changed=3 page_sha256=9da5df5949c7b0474d699777b33bfb3c0afee74167059481a31dd4216747a334 answers_sha256=19d4a0b97fcda1c3d9f97d7e3682004e41f3a8f983280d180cfd972cddd421c7 unknown_commands=0
2026-12-02 19:52:45 UTC  DONE  all conditions hold
2026-12-02 19:54:29 UTC  DONE  all conditions hold
```
