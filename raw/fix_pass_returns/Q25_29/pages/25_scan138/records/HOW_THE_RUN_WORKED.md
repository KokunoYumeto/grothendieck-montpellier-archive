# How the run worked: Q25_29_25_138

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_29_25_138

Page: cote 25, scan 138. Written by tools/done.py from out/progress.log, 2026-12-03 14:05:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:00:53 UTC  PLACES  places=1 pictures=6 his=0 placed_by_map=8
2026-12-03 14:01:52 UTC  CROP  P06 P06_c01.jpg scan_box=197,1866,764,1932 size=700x81
2026-12-03 14:02:45 UTC  CROP  P02 P02_c01.jpg scan_box=672,394,822,481 size=700x406
2026-12-03 14:03:11 UTC  READINGS  places=1 letters=1 seen_sha256=f4d8c5d7ffe2779ed0bf072fe28e5fc712c1ed0fca11f76f4833808f4b9960e7
2026-12-03 14:04:13 UTC  CROP  X01 X01_c01.jpg scan_box=775,269,890,322 size=700x323 on=G01
2026-12-03 14:04:13 UTC  CROP  X02 X02_c01.jpg scan_box=716,395,811,479 size=700x619 on=G02
2026-12-03 14:05:37 UTC  APPLY  places=1 changed=3 page_sha256=f271ee959e70ad58c7d2a23cfbf199e775b4365cd9eaac9920c94d8a32a50f29 answers_sha256=165ef27f6ee315d6c5d2b6d072e52491307621f27ca7d1dee805d439a95110fa unknown_commands=0
2026-12-03 14:05:37 UTC  DONE  all conditions hold
```
