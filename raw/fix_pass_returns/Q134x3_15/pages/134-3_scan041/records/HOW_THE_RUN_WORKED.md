# How the run worked: Q134x3_15_134-3_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x3_15_134-3_041

Page: cote 134-3, scan 41. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:08:14 UTC  PLACES  places=1 pictures=7 his=0 placed_by_map=30
2026-12-03 16:09:02 UTC  CROP  P09 P09_c01.jpg scan_box=907,868,985,925 size=700x512
2026-12-03 16:09:02 UTC  CROP  X01 X01_c01.jpg scan_box=1126,2056,1228,2104 size=700x329 on=G07
2026-12-03 16:09:02 UTC  CROP  P21 P21_c01.jpg scan_box=1349,1779,1452,1852 size=700x496 on=G06
2026-12-03 16:09:31 UTC  READINGS  places=1 letters=1 seen_sha256=8117d8fc3f224bd6972975181018cebe5870c9c997434454ad6e6069e3856823
2026-12-03 16:11:01 UTC  CROP  X02 X02_c01.jpg scan_box=472,177,713,218 size=700x119 on=G01
2026-12-03 16:11:01 UTC  CROP  X03 X03_c01.jpg scan_box=974,217,1046,280 size=700x612 on=G01
2026-12-03 16:13:00 UTC  APPLY  places=1 changed=4 page_sha256=59384856dbb2d7aedc57249af2aa6abb163e624d09c6c21529df6e943613b830 answers_sha256=3c3e8f53a4feedbc3624d49df3af144665ce47327eda7a9e54bb45e88159a5d9 unknown_commands=0
2026-12-03 16:13:00 UTC  DONE  all conditions hold
2026-12-03 16:24:14 UTC  DONE  all conditions hold
```
