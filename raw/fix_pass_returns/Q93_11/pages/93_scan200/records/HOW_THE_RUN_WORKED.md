# How the run worked: Q93_11_93_200

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_11_93_200

Page: cote 93, scan 200. Written by tools/done.py from out/progress.log, 2026-12-02 19:37:48 UTC.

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
| INK | 1 |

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
2026-12-02 19:35:44 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 19:36:14 UTC  CROP  P01 P01_c01.jpg scan_box=835,110,1148,225 size=700x257
2026-12-02 19:36:40 UTC  READINGS  places=1 letters=2 seen_sha256=f76dc9326c399db9345f13c046ba62428bf8c4720f6ef9c39fd2c8eed377f92e
2026-12-02 19:37:48 UTC  APPLY  places=1 changed=1 page_sha256=3c9dd21587b02a0f60fd3c204cb34f9ab709769c223d5348d93b35480f7f0df5 answers_sha256=e0cce1077e5055d1606c19b7cab91f74c50388891678b075b5447276e47d1de9 unknown_commands=0
2026-12-02 19:37:48 UTC  DONE  all conditions hold
```
