# How the run worked: Q158_09_158_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_09_158_051

Page: cote 158, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:22:34 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=20
2026-12-02 09:23:44 UTC  CROP  P02 P02_c01.jpg scan_box=262,220,469,319 size=700x335
2026-12-02 09:23:45 UTC  CROP  P03 P03_c01.jpg scan_box=551,206,985,327 size=700x195
2026-12-02 09:23:45 UTC  CROP  P04 P04_c01.jpg scan_box=982,277,1491,346 size=700x95
2026-12-02 09:23:45 UTC  CROP  P07 P07_c01.jpg scan_box=886,1003,952,1101 size=471x700
2026-12-02 09:23:45 UTC  CROP  P08 P08_c01.jpg scan_box=906,1167,1275,1258 size=700x173
2026-12-02 09:23:45 UTC  CROP  P09 P09_c01.jpg scan_box=889,1232,1528,1324 size=700x101
2026-12-02 09:23:45 UTC  CROP  P10 P10_c01.jpg scan_box=681,1337,849,1434 size=700x404
2026-12-02 09:23:45 UTC  CROP  P11 P11_c01.jpg scan_box=1222,1275,1601,1399 size=700x229
2026-12-02 09:23:46 UTC  CROP  P13 P13_c01.jpg scan_box=1441,2042,1622,2129 size=700x336
2026-12-02 09:23:46 UTC  CROP  P16 P16_c01.jpg scan_box=842,1708,1163,1822 size=700x249
2026-12-02 09:23:46 UTC  CROP  P17 P17_c01.jpg scan_box=552,1848,932,1971 size=700x227
2026-12-02 09:23:46 UTC  CROP  P19 P19_c01.jpg scan_box=1198,1896,1335,2011 size=700x588
2026-12-02 09:24:48 UTC  CROP  P13 P13_c02.jpg scan_box=1406,1390,1579,1467 size=700x312 on=G02
2026-12-02 09:24:49 UTC  CROP  P21 P21_c01.jpg scan_box=718,11,882,96 size=700x363 on=page.jpg
2026-12-02 09:25:27 UTC  READINGS  places=13 letters=26 seen_sha256=022b43f20716f2c7d58be2d5b9a9b67d374313a1d47d9e6217260122654d50ff
2026-12-02 09:27:08 UTC  CROP  P07 P07_c02.jpg scan_box=295,1057,496,1153 size=700x334
2026-12-02 09:28:53 UTC  APPLY  places=13 changed=3 page_sha256=ef4bf682ecad2587a9768f98387df76910f197a907753873cf72e85eb64c860f answers_sha256=24f42895a933c3557cd3e7c8b03fa60ae87d91dccfd9a4e428988293037f745f unknown_commands=0
2026-12-02 09:28:53 UTC  DONE  all conditions hold
2026-12-02 09:53:03 UTC  DONE  all conditions hold
```
