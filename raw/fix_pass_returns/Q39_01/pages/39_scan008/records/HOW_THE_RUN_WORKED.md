# How the run worked: Q39_01_39_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q39_01_39_008

Page: cote 39, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 1 |

| decided by | places |
|---|---|
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:22:22 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=1
2026-12-02 09:23:38 UTC  CROP  P01 P01_c01.jpg scan_box=1042,23,1432,196 size=700x311
2026-12-02 09:23:38 UTC  CROP  P01 P01_c02.jpg scan_box=743,344,1248,657 size=700x434
2026-12-02 09:23:38 UTC  CROP  P01 P01_c03.jpg scan_box=559,678,1096,847 size=700x220
2026-12-02 09:23:39 UTC  CROP  P01 P01_c04.jpg scan_box=543,1025,1088,1182 size=700x202
2026-12-02 09:23:39 UTC  CROP  P02 P02_c01.jpg scan_box=990,1812,1634,2090 size=700x302
2026-12-02 09:25:17 UTC  READINGS  places=2 letters=4 seen_sha256=1cf9a40d7ba5083f1a8a2e4e7bc8d5c9712ce94df6ed968143433084c854a331
2026-12-02 09:28:22 UTC  APPLY  places=2 changed=1 page_sha256=733543f408a5b4a9fdbf3e7e4a15334443d34cf400b58c6becd321a88fde2979 answers_sha256=e56d6e832a1c276341531c43f20a52ab3bfe96414838a0799869d22afc1af693 unknown_commands=0
2026-12-02 09:28:22 UTC  DONE  all conditions hold
2026-12-02 09:52:25 UTC  DONE  all conditions hold
```
