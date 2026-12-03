# How the run worked: Q57_34_57_246

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_34_57_246

Page: cote 57, scan 246. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:49 UTC.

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
| open | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:54 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-03 15:23:44 UTC  CROP  P01 P01_c01.jpg scan_box=1048,1739,1650,2115 size=700x437 on=page.jpg
2026-12-03 15:24:19 UTC  READINGS  places=1 letters=2 seen_sha256=69e7a5995a32d1afbeb4dfe0d449077cd986db37b765f8af303e1cfc91794f78
2026-12-03 15:24:49 UTC  APPLY  places=1 changed=0 page_sha256=43a47c536aaac091bbd4ddce155607fbca8d0e4d046da3aab85dfb3547aba6f5 answers_sha256=213eb3dd4286156f4c0af930d8378d7f7d770989a42709f7f3a6066daa845fb2 unknown_commands=0
2026-12-03 15:24:49 UTC  DONE  all conditions hold
```
