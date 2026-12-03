# How the run worked: Q135_08_135_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_08_135_048

Page: cote 135, scan 48. Written by tools/done.py from out/progress.log, 2026-12-03 08:09:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 2 |

| decided by | places |
|---|---|
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:06:42 UTC  PLACES  places=2 pictures=6 his=0 placed_by_map=19
2026-12-03 08:07:33 UTC  CROP  P15 P15_c01.jpg scan_box=758,1588,910,1645 size=700x262
2026-12-03 08:07:33 UTC  CROP  P15 P15_c02.jpg scan_box=764,1856,904,1913 size=700x285
2026-12-03 08:07:33 UTC  CROP  P15 P15_c03.jpg scan_box=1224,1842,1410,1913 size=700x267
2026-12-03 08:07:33 UTC  CROP  P19 P19_c01.jpg scan_box=805,2190,968,2246 size=700x240
2026-12-03 08:07:33 UTC  CROP  P19 P19_c02.jpg scan_box=625,2325,775,2398 size=700x341
2026-12-03 08:07:33 UTC  CROP  P19 P19_c03.jpg scan_box=1049,2326,1211,2393 size=700x290
2026-12-03 08:08:54 UTC  READINGS  places=2 letters=4 seen_sha256=b189a6cbbfdceb160354b6e6647828370d3f0cd98a7e2bc95206d20ae99a3e95
2026-12-03 08:09:23 UTC  APPLY  places=2 changed=0 page_sha256=8b51fe94b7acf9f09864dd1a5fca0379d6a3318dd9ddcce86f0640bd463c1903 answers_sha256=76ebc9d15f7450e0fcac13113e53587194cf9012b447c1f2f1da1d0048b73ecf unknown_commands=0
2026-12-03 08:09:23 UTC  DONE  all conditions hold
2026-12-03 08:09:24 UTC  PLACES  places=2 pictures=6 his=0 placed_by_map=19
2026-12-03 08:09:45 UTC  APPLY  places=2 changed=0 page_sha256=8b51fe94b7acf9f09864dd1a5fca0379d6a3318dd9ddcce86f0640bd463c1903 answers_sha256=76ebc9d15f7450e0fcac13113e53587194cf9012b447c1f2f1da1d0048b73ecf unknown_commands=0
2026-12-03 08:09:45 UTC  DONE  all conditions hold
```
