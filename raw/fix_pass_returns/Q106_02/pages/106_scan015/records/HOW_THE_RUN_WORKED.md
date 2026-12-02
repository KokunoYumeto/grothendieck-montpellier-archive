# How the run worked: Q106_02_106_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q106_02_106_015

Page: cote 106, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 2 |

| decided by | places |
|---|---|
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:54:57 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=2
2026-12-02 11:56:26 UTC  CROP  P03 P03_c01.jpg scan_box=1470,1812,1954,2046 size=700x338 on=page.jpg
2026-12-02 11:56:27 UTC  CROP  P04 P04_c01.jpg scan_box=1476,2020,2095,2628 size=700x688 on=page.jpg
2026-12-02 11:57:09 UTC  CROP  P01 P01_c01.jpg scan_box=800,1126,858,1407 size=144x700 on=page.jpg
2026-12-02 11:57:09 UTC  CROP  P02 P02_c01.jpg scan_box=836,1126,899,1407 size=157x700 on=page.jpg
2026-12-02 11:57:09 UTC  CROP  P03 P03_c02.jpg scan_box=1507,2046,2074,2285 size=700x295 on=page.jpg
2026-12-02 11:57:09 UTC  CROP  P04 P04_c02.jpg scan_box=1486,2300,1876,2607 size=700x551 on=page.jpg
2026-12-02 11:58:08 UTC  READINGS  places=4 letters=8 seen_sha256=67908ac38970353acb377941f8dde1ae94369ca6968b8e62a7c7beece90281e4
2026-12-02 12:00:19 UTC  APPLY  places=4 changed=2 page_sha256=33913d8edc241390a2aa8b8b8af947f47f83d654a792548cd36723e1a86f5f10 answers_sha256=996129ad515b4704e6c451a46cd9fe934a0aebbe79ecc95391b181db149594c5 unknown_commands=0
2026-12-02 12:00:19 UTC  DONE  all conditions hold
2026-12-02 12:08:37 UTC  DONE  all conditions hold
```
