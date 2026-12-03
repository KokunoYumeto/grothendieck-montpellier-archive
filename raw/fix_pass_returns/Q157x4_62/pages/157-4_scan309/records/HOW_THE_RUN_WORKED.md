# How the run worked: Q157x4_62_157-4_309

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_62_157-4_309

Page: cote 157-4, scan 309. Written by tools/done.py from out/progress.log, 2026-12-03 16:59:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:55:11 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=13
2026-12-03 16:55:50 UTC  CROP  P02 P02_c01.jpg scan_box=953,221,1238,351 size=700x319
2026-12-03 16:55:51 UTC  CROP  P04 P04_c01.jpg scan_box=287,696,412,782 size=700x482
2026-12-03 16:55:51 UTC  CROP  P06 P06_c01.jpg scan_box=1259,794,1506,906 size=700x317
2026-12-03 16:55:51 UTC  CROP  P08 P08_c01.jpg scan_box=676,1229,951,1351 size=700x311
2026-12-03 16:55:52 UTC  CROP  P09 P09_c01.jpg scan_box=1332,1362,1633,1470 size=700x251
2026-12-03 16:55:52 UTC  CROP  P10 P10_c01.jpg scan_box=291,1647,450,1754 size=700x471
2026-12-03 16:55:52 UTC  CROP  P11 P11_c01.jpg scan_box=1182,1692,1335,1768 size=700x348
2026-12-03 16:56:56 UTC  READINGS  places=7 letters=7 seen_sha256=fc2b4dd45298c10f825034d12b518356f4ee9ecb0d9b0e4e055e4d37ba231fca
2026-12-03 16:59:12 UTC  APPLY  places=7 changed=3 page_sha256=fe9c3d7f58807c3923e2293c6052853b4a691ef035ff33595e5be2569572aa66 answers_sha256=00dea0cb7736ea84ef116c80b944c7def1e86c13b9205f05fac8aaac8107c9de unknown_commands=0
2026-12-03 16:59:12 UTC  DONE  all conditions hold
```
