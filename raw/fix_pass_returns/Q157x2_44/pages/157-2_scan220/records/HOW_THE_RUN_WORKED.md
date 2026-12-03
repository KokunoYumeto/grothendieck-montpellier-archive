# How the run worked: Q157x2_44_157-2_220

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_44_157-2_220

Page: cote 157-2, scan 220. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:55 UTC.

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
| mine | 5 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:46 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=15
2026-12-03 15:43:17 UTC  CROP  P02 P02_c01.jpg scan_box=571,603,996,689 size=700x142
2026-12-03 15:43:18 UTC  CROP  P03 P03_c01.jpg scan_box=433,768,728,934 size=700x394
2026-12-03 15:43:18 UTC  CROP  P03 P03_c02.jpg scan_box=707,773,936,943 size=700x520
2026-12-03 15:43:18 UTC  CROP  P07 P07_c01.jpg scan_box=1255,1457,1509,1544 size=700x240
2026-12-03 15:43:19 UTC  CROP  P09 P09_c01.jpg scan_box=1454,1643,1637,1736 size=700x356
2026-12-03 15:43:19 UTC  CROP  P12 P12_c01.jpg scan_box=1474,2009,1645,2099 size=700x368 on=G05
2026-12-03 15:43:41 UTC  READINGS  places=5 letters=5 seen_sha256=b78d014a7ccdd8f3d6805ff3b0c57bc6ef49772a9e28020d9942b00f1182b55a
2026-12-03 15:44:29 UTC  CROP  X01 X01_c01.jpg scan_box=405,1613,645,1710 size=700x283 on=G04
2026-12-03 15:45:15 UTC  APPLY  places=5 changed=6 page_sha256=6722c947cea52ca7a167db29711ba99375aadddc659a84e08785aeb0e79a5c14 answers_sha256=a09c11261c732bd5c4985f5e327b93b8df3266e913478bbff8050c2cb2d0d11c unknown_commands=0
2026-12-03 15:45:15 UTC  DONE  all conditions hold
2026-12-03 15:58:55 UTC  DONE  all conditions hold
```
