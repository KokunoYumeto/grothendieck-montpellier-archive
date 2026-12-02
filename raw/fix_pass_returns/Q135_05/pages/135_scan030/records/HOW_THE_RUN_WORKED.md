# How the run worked: Q135_05_135_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_05_135_030

Page: cote 135, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:04 UTC.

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
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:48:58 UTC  PLACES  places=1 pictures=2 his=0 placed_by_map=2
2026-12-02 11:49:27 UTC  CROP  P01 P01_c01.jpg scan_box=271,42,486,118 size=700x247
2026-12-02 11:49:27 UTC  CROP  X01 X01_c01.jpg scan_box=1169,204,1399,295 size=700x277 on=G02
2026-12-02 11:49:27 UTC  CROP  X02 X02_c01.jpg scan_box=866,139,1047,192 size=700x205 on=G02
2026-12-02 11:49:42 UTC  READINGS  places=1 letters=2 seen_sha256=0de9f162580494095aef5c237be58a0932fe169cf27c76bd67dd137081260fa4
2026-12-02 11:49:54 UTC  APPLY  places=1 changed=1 page_sha256=fe65d5a524503987903a5fb65ead57f041a47c1fa33c4da1f4270a449bc41171 answers_sha256=7fafabf57506b90cb2c352c40d6a9c7fd63e73b6d86d95c5fa62ccad57ceadda unknown_commands=0
2026-12-02 11:49:54 UTC  DONE  all conditions hold
2026-12-02 12:04:04 UTC  DONE  all conditions hold
```
