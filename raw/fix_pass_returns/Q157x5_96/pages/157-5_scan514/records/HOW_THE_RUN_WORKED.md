# How the run worked: Q157x5_96_157-5_514

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_96_157-5_514

Page: cote 157-5, scan 514. Written by tools/done.py from out/progress.log, 2026-12-03 17:28:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 1 |

| confidence | places |
|---|---|
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:19:53 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-03 17:21:36 UTC  CROP  P01 P01_c01.jpg scan_box=937,411,1627,816 size=700x411
2026-12-03 17:21:37 UTC  CROP  P01 P01_c02.jpg scan_box=256,570,944,873 size=700x308
2026-12-03 17:21:37 UTC  CROP  P01 P01_c03.jpg scan_box=1006,1348,1665,1718 size=700x393
2026-12-03 17:22:23 UTC  READINGS  places=1 letters=1 seen_sha256=c5d3fd70c2d6d994a86553d3921eb54d784a4170922c5146f5c956666e0b291c
2026-12-03 17:23:55 UTC  CROP  P02 P02_c01.jpg scan_box=90,66,208,486 size=197x700 on=G01
2026-12-03 17:27:47 UTC  APPLY  places=1 changed=1 page_sha256=7423ca144190582c9c353bb4c49a8b9542cdbb2ffa05b189dd140fed726422d2 answers_sha256=a30ad49eefc75cf6c72777215cc5d2ede0f2a81cd86ff57b9f1692e0e69cd400 unknown_commands=0
2026-12-03 17:27:48 UTC  DONE  all conditions hold
2026-12-03 17:28:21 UTC  DONE  all conditions hold
```
