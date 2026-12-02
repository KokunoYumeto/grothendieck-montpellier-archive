# How the run worked: Q105_03_105_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_03_105_003

Page: cote 105, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:14 UTC.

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
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:31:53 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 11:32:44 UTC  CROP  P01 P01_c01.jpg scan_box=992,82,1498,241 size=700x220
2026-12-02 11:32:44 UTC  CROP  P01 P01_c02.jpg scan_box=666,545,1095,669 size=700x202
2026-12-02 11:32:44 UTC  CROP  P01 P01_c03.jpg scan_box=1000,431,1664,555 size=700x131
2026-12-02 11:33:24 UTC  READINGS  places=1 letters=2 seen_sha256=83088d6ac51ffd3f3c4bb11f52b6ebae23d20b72f8af271202880335755669ec
2026-12-02 11:35:33 UTC  APPLY  places=1 changed=1 page_sha256=aa5982acd44fc0f306ab2b647000e10558a75a18c21913c7b4cf4a12310a22ec answers_sha256=e874d55eaa579a12a3a55653eb47d1a02d75e2bbd0e6e42e1af08423f56794d9 unknown_commands=0
2026-12-02 11:35:33 UTC  DONE  all conditions hold
2026-12-02 12:06:14 UTC  DONE  all conditions hold
```
