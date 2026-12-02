# How the run worked: Q19_14_19_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_14_19_077

Page: cote 19, scan 77. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 2 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:48:45 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=2
2026-12-02 08:49:51 UTC  CROP  P01 P01_c01.jpg scan_box=1595,31,1763,128 size=700x404 on=page.jpg
2026-12-02 08:49:52 UTC  CROP  P02 P02_c01.jpg scan_box=631,231,716,335 size=572x700 on=page.jpg
2026-12-02 08:50:21 UTC  READINGS  places=2 letters=4 seen_sha256=3ba22094d2f3ac99713330379e67238a4ea5c093c2f24027e20596f029190082
2026-12-02 08:51:15 UTC  APPLY  places=2 changed=2 page_sha256=1195cbab51a628022261186672208d43f81aaa35abece48a03bb7ea68679ad92 answers_sha256=99440e258ef4c5b6559bee4002fcaee92147ed2483a05e5ff2c1b1255555f861 unknown_commands=0
2026-12-02 08:51:15 UTC  DONE  all conditions hold
2026-12-02 09:30:33 UTC  DONE  all conditions hold
2026-12-02 09:33:10 UTC  DONE  all conditions hold
```
