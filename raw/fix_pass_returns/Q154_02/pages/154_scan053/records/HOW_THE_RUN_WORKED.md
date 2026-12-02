# How the run worked: Q154_02_154_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_02_154_053

Page: cote 154, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 1 |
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
2026-12-02 08:47:32 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 08:47:54 UTC  CROP  P01 P01_c01.jpg scan_box=1206,1592,1354,1637 size=700x213
2026-12-02 08:48:15 UTC  READINGS  places=1 letters=2 seen_sha256=6c993433db8747609ccc0fefd99ba7e63c7f0b4d8fcb8b4e698a2de1e25dcb2f
2026-12-02 08:48:46 UTC  CROP  X01 X01_c01.jpg scan_box=451,1308,815,1376 size=700x131 on=page.jpg
2026-12-02 08:49:08 UTC  APPLY  places=1 changed=1 page_sha256=7b2e3caed14bdcb2d28b19ab896d0d5078acdf2df49fb8fa8049c815081926c6 answers_sha256=7b7bf8393c6a13eeec7c9826e8ef7f5a114d735500b5c308df3056832afa2952 unknown_commands=0
2026-12-02 08:49:08 UTC  DONE  all conditions hold
2026-12-02 09:12:49 UTC  DONE  all conditions hold
```
