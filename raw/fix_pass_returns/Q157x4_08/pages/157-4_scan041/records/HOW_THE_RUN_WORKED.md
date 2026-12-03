# How the run worked: Q157x4_08_157-4_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_08_157-4_041

Page: cote 157-4, scan 41. Written by tools/done.py from out/progress.log, 2026-12-03 17:30:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:26:17 UTC  PLACES  places=3 pictures=5 his=0 placed_by_map=7
2026-12-03 17:27:01 UTC  CROP  P05 P05_c01.jpg scan_box=207,1883,454,1968 size=700x241
2026-12-03 17:27:02 UTC  CROP  P06 P06_c01.jpg scan_box=1200,1932,1323,1993 size=700x347
2026-12-03 17:27:02 UTC  CROP  P07 P07_c01.jpg scan_box=1544,1933,1657,1997 size=700x396
2026-12-03 17:27:21 UTC  READINGS  places=3 letters=3 seen_sha256=3b5bc420a86026d394f052710858fbc44addb52292c5fffe6075bc2965d66348
2026-12-03 17:28:32 UTC  CROP  P01 P01_c01.jpg scan_box=1123,319,1265,396 size=700x380
2026-12-03 17:28:32 UTC  CROP  P03 P03_c01.jpg scan_box=961,1009,1114,1094 size=700x389
2026-12-03 17:30:03 UTC  APPLY  places=3 changed=5 page_sha256=c159cf5bf85a4de7cf13bbb23ae3a84f2b05859b209252b6a88442db6e91a6ae answers_sha256=67b9a13fe3aa086d9126ac7e5555502e42e3a45ec27c5a49be8b90a88bd75f0f unknown_commands=0
2026-12-03 17:30:03 UTC  DONE  all conditions hold
2026-12-03 17:30:39 UTC  DONE  all conditions hold
```
