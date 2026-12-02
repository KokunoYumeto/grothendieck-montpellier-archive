# How the run worked: Q14_18_14_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_18_14_132

Page: cote 14, scan 132. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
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
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:10:06 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=2
2026-12-02 12:11:18 UTC  CROP  P01 P01_c01.jpg scan_box=32,1091,135,1237 size=494x700 on=page.jpg
2026-12-02 12:11:18 UTC  CROP  P01 P01_c02.jpg scan_box=142,951,193,1048 size=368x700
2026-12-02 12:11:18 UTC  CROP  P01 P01_c03.jpg scan_box=143,1099,221,1208 size=501x700
2026-12-02 12:11:19 UTC  CROP  P01 P01_c04.jpg scan_box=102,1274,169,1433 size=295x700
2026-12-02 12:11:52 UTC  READINGS  places=2 letters=4 seen_sha256=279c7dabae5cb01de32ce4aafdbbc1726bd83199c159a1d0d4d5d7a7e4b00025
2026-12-02 12:14:06 UTC  APPLY  places=2 changed=1 page_sha256=a7d758bc8072ca85faf132091b97714015cba2eaa9f2d1a39f3b07219392fb09 answers_sha256=e42139444b7c2a522ec0d10b2527ecdc7fd9bff9203cf0a99cea667f42a17dd2 unknown_commands=0
2026-12-02 12:14:06 UTC  DONE  all conditions hold
2026-12-02 12:16:50 UTC  DONE  all conditions hold
```
