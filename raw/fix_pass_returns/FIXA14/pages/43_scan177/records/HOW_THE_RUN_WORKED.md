# How the run worked: FIXA14_43_177

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA14_43_177

Page: cote 43, scan 177. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:21 UTC.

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
| mine | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:17:54 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-01 11:18:15 UTC  CROP  P01 P01_c01.jpg scan_box=439,62,578,132 size=700x353
2026-12-01 11:18:15 UTC  CROP  P01 P01_c02.jpg scan_box=265,201,363,268 size=700x479
2026-12-01 11:18:15 UTC  CROP  P01 P01_c03.jpg scan_box=270,312,784,556 size=700x332 on=page.jpg
2026-12-01 11:18:40 UTC  READINGS  places=1 letters=2 seen_sha256=862c65a51c0718235fba19008176ffd23e563c6d1ab3c93fbc94021550eb8127
2026-12-01 11:19:11 UTC  APPLY  places=1 changed=1 page_sha256=dccc1c4f1b3cd00f61d998689915188d155374f43ad2df614c0f0dd160431010 answers_sha256=ca7983d825333b1fc7f692f110de0128a3a7f3f86ddaabe63037616bbf8bf978 unknown_commands=0
2026-12-01 11:19:11 UTC  DONE  all conditions hold
2026-12-01 11:19:21 UTC  DONE  all conditions hold
```
