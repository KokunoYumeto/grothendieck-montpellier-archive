# How the run worked: Q119_07_119_290

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_07_119_290

Page: cote 119, scan 290. Written by tools/done.py from out/progress.log, 2026-12-03 08:21:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 1 |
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
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:16:12 UTC  PLACES  places=1 pictures=6 his=0 placed_by_map=21
2026-12-03 08:16:39 UTC  CROP  P07 P07_c01.jpg scan_box=1053,1041,1256,1109 size=700x234
2026-12-03 08:17:14 UTC  READINGS  places=1 letters=1 seen_sha256=0ca165a67455aa33fc764c41daea17a05821191fcc8c1d769450253f3cdbab84
2026-12-03 08:17:58 UTC  CROP  P20 P20_c01.jpg scan_box=1121,1862,1239,1921 size=700x350 on=G06
2026-12-03 08:20:44 UTC  APPLY  places=1 changed=1 page_sha256=05ba160bcac18c1073fda7e1e194554673ab26a5647dcd5f7240a272c3a5a916 answers_sha256=2d4201d9a092763a6d5962ee9edd3719c482951dbf9d51acd25ba9d98afa0f1b unknown_commands=0
2026-12-03 08:20:44 UTC  DONE  all conditions hold
2026-12-03 08:21:46 UTC  DONE  all conditions hold
```
