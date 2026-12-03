# How the run worked: Q29_13_29_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_13_29_077

Page: cote 29, scan 77. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:07 UTC.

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
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:25 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=7
2026-12-03 15:45:56 UTC  CROP  P01 P01_c01.jpg scan_box=1237,123,1469,201 size=700x235
2026-12-03 15:45:56 UTC  CROP  P02 P02_c01.jpg scan_box=315,460,498,536 size=700x291
2026-12-03 15:45:57 UTC  CROP  P03 P03_c01.jpg scan_box=622,583,854,660 size=700x232
2026-12-03 15:45:58 UTC  CROP  P08 P08_c01.jpg scan_box=45,880,363,1159 size=700x614 on=page.jpg
2026-12-03 15:45:59 UTC  CROP  P08 P08_c02.jpg scan_box=61,1025,198,1148 size=700x628 on=page.jpg
2026-12-03 15:45:59 UTC  CROP  P09 P09_c01.jpg scan_box=57,1426,336,1674 size=700x622 on=page.jpg
2026-12-03 15:47:06 UTC  READINGS  places=4 letters=6 seen_sha256=7ff39da941fc1decae64a9d9cd6558495a6cdb2e79e6791908f0e5be83181ef5
2026-12-03 15:48:32 UTC  APPLY  places=4 changed=3 page_sha256=7cbc4489fd420fb5e840547c2db336ead215014c36798f94fa882332d3bada30 answers_sha256=8414193cde7abac6b391b349873fb47aa2b6bf0695edeba999ca4be2dacde6ba unknown_commands=0
2026-12-03 15:48:32 UTC  DONE  all conditions hold
2026-12-03 15:49:07 UTC  DONE  all conditions hold
```
