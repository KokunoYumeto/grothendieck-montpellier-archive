# How the run worked: Q119_09_119_304

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_09_119_304

Page: cote 119, scan 304. Written by tools/done.py from out/progress.log, 2026-12-03 08:22:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |

| decided by | places |
|---|---|
| SKELETON | 6 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:16:16 UTC  PLACES  places=7 pictures=7 his=0 placed_by_map=8
2026-12-03 08:17:11 UTC  CROP  P01 P01_c01.jpg scan_box=735,115,910,160 size=700x180 on=G01
2026-12-03 08:17:12 UTC  CROP  P04 P04_c01.jpg scan_box=1346,1092,1399,1139 size=700x621
2026-12-03 08:17:12 UTC  CROP  P06 P06_c01.jpg scan_box=604,1744,823,1787 size=700x137
2026-12-03 08:19:34 UTC  READINGS  places=7 letters=13 seen_sha256=df35b38669ab760b7dc825a654094cb162454593a1bd643dabcf769e43552384
2026-12-03 08:20:41 UTC  CROP  X01 X01_c01.jpg scan_box=48,64,112,196 size=339x700 on=page.jpg
2026-12-03 08:20:41 UTC  CROP  X02 X02_c01.jpg scan_box=831,1494,890,1537 size=700x510 on=G05
2026-12-03 08:21:50 UTC  CROP  X03 X03_c01.jpg scan_box=1566,28,1659,112 size=700x632 on=page.jpg
2026-12-03 08:22:28 UTC  APPLY  places=7 changed=2 page_sha256=46fff44858729a827ec7df56d8a5513e934e885e76baa9c54013e8d3d7ef3d54 answers_sha256=98a27fb20d281ceb8d65d37af3005a8af6b7931703b2ad3aa7fe8d09c3062942 unknown_commands=0
2026-12-03 08:22:28 UTC  DONE  all conditions hold
2026-12-03 08:22:54 UTC  DONE  all conditions hold
```
