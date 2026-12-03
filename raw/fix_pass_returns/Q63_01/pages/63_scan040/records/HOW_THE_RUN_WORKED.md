# How the run worked: Q63_01_63_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63_01_63_040

Page: cote 63, scan 40. Written by tools/done.py from out/progress.log, 2026-12-03 08:26:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:21:37 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-03 08:22:07 UTC  CROP  P01 P01_c01.jpg scan_box=183,478,369,551 size=700x275
2026-12-03 08:22:19 UTC  READINGS  places=1 letters=1 seen_sha256=ddf74e749fefffa6803be414c05d0a9143399c101867cda1b341ef8acee08f21
2026-12-03 08:23:44 UTC  CROP  X01 X01_c01.jpg scan_box=194,760,705,845 size=700x116 on=page.jpg
2026-12-03 08:23:44 UTC  CROP  X01 X01_c02.jpg scan_box=646,760,1056,845 size=700x145 on=page.jpg
2026-12-03 08:24:43 UTC  APPLY  places=1 changed=1 page_sha256=cd81756ccdce25a9cfa6c783096f65c334ed6ba9c4473a573b9a217e3b961edf answers_sha256=a29ab54e4d9d0426237862fac09db94b3c043b122752ba421aec1f6d984fe309 unknown_commands=0
2026-12-03 08:24:43 UTC  DONE  all conditions hold
2026-12-03 08:25:55 UTC  DONE  all conditions hold
2026-12-03 08:26:39 UTC  DONE  all conditions hold
```
