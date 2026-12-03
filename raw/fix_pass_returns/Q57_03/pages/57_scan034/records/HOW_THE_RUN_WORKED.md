# How the run worked: Q57_03_57_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_03_57_034

Page: cote 57, scan 34. Written by tools/done.py from out/progress.log, 2026-12-03 14:49:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:38:28 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-03 14:39:24 UTC  CROP  P01 P01_c01.jpg scan_box=366,28,969,118 size=700x104
2026-12-03 14:39:24 UTC  CROP  P01 P01_c02.jpg scan_box=566,99,1048,197 size=700x142
2026-12-03 14:39:39 UTC  CROP  P01 P01_c03.jpg scan_box=1152,91,1408,217 size=700x345 on=page.jpg
2026-12-03 14:39:58 UTC  READINGS  places=1 letters=2 seen_sha256=9587c56a36d43bf5537c7676b84e9b9a487595b140363042f7c1994057c906fd
2026-12-03 14:42:48 UTC  APPLY  places=1 changed=1 page_sha256=7ca0092f29688167f99e8ad26c2703742fa7808c7529f7f6169acc34707081d4 answers_sha256=fb307e22a7825fdbc5ae7900497729dffc0aa704982103b2467a999eceebdfcc unknown_commands=0
2026-12-03 14:42:48 UTC  DONE  all conditions hold
2026-12-03 14:49:51 UTC  DONE  all conditions hold
```
