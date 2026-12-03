# How the run worked: Q157x3_41_157-3_204

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_41_157-3_204

Page: cote 157-3, scan 204. Written by tools/done.py from out/progress.log, 2026-12-03 19:00:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:48:36 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=17
2026-12-03 18:49:21 UTC  CROP  P01 P01_c01.jpg scan_box=549,266,769,368 size=700x325
2026-12-03 18:49:21 UTC  CROP  P01 P01_c02.jpg scan_box=843,219,1127,422 size=700x500
2026-12-03 18:49:21 UTC  CROP  P03 P03_c01.jpg scan_box=1388,407,1613,497 size=700x280
2026-12-03 18:49:21 UTC  CROP  P04 P04_c01.jpg scan_box=323,580,408,675 size=626x700
2026-12-03 18:49:21 UTC  CROP  P13 P13_c01.jpg scan_box=387,1596,687,1709 size=700x264
2026-12-03 18:49:22 UTC  CROP  P15 P15_c01.jpg scan_box=1360,1561,1593,1655 size=700x282
2026-12-03 18:50:02 UTC  READINGS  places=5 letters=5 seen_sha256=e2b658530d48a083948938f26c6040342ae59e72a47ea8ab159e02a75014ab02
2026-12-03 18:50:57 UTC  CROP  X01 X01_c01.jpg scan_box=499,1419,700,1492 size=700x254 on=G04
2026-12-03 18:51:27 UTC  APPLY  places=5 changed=4 page_sha256=00962b70e8638223ed171e5ab9b4c15717f91f4a008ad5aa0c6350b97f297431 answers_sha256=deb7fa5b8eb2514c354423f9f2b880f9c65bb4d7ff6d68529cec7ddbe4ae926e unknown_commands=0
2026-12-03 18:51:27 UTC  DONE  all conditions hold
2026-12-03 19:00:40 UTC  DONE  all conditions hold
```
