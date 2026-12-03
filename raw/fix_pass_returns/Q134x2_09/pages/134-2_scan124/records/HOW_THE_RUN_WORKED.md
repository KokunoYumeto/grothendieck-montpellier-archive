# How the run worked: Q134x2_09_134-2_124

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_09_134-2_124

Page: cote 134-2, scan 124. Written by tools/done.py from out/progress.log, 2026-12-03 08:20:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| SENSE | 1 |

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
2026-12-03 08:13:02 UTC  PLACES  places=1 pictures=9 his=0 placed_by_map=31
2026-12-03 08:13:52 UTC  CROP  P32 P32_c01.jpg scan_box=55,1316,287,1436 size=700x362 on=page.jpg
2026-12-03 08:13:52 UTC  CROP  X01 X01_c01.jpg scan_box=874,1702,967,1752 size=700x376 on=G07
2026-12-03 08:14:33 UTC  READINGS  places=1 letters=1 seen_sha256=ddf0e1e96416fa2ade465a1f1dddce36fc4b18fa76c433341cfd09b53914f7c4
2026-12-03 08:15:33 UTC  APPLY  places=1 changed=1 page_sha256=7d147f9d2ec64f6521a47f2c1981a3af455402a6cbf14f7b328a899e26c09d3b answers_sha256=97f976d9a7c10480da7da905b3ce9479d438c93b4a2ceceea5088aebb7f9f5a5 unknown_commands=0
2026-12-03 08:15:33 UTC  DONE  all conditions hold
2026-12-03 08:20:13 UTC  DONE  all conditions hold
```
