# How the run worked: Q157x1_38_157-1_195

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_38_157-1_195

Page: cote 157-1, scan 195. Written by tools/done.py from out/progress.log, 2026-12-03 18:59:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:52:09 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=19
2026-12-03 18:52:56 UTC  CROP  P01 P01_c01.jpg scan_box=214,93,410,187 size=700x336
2026-12-03 18:52:56 UTC  CROP  P04 P04_c01.jpg scan_box=189,312,740,411 size=700x126
2026-12-03 18:52:56 UTC  CROP  P09 P09_c01.jpg scan_box=979,462,1632,553 size=700x98
2026-12-03 18:52:56 UTC  CROP  P13 P13_c01.jpg scan_box=581,1095,788,1199 size=700x352
2026-12-03 18:52:57 UTC  CROP  P19 P19_c01.jpg scan_box=329,1866,469,1963 size=700x485
2026-12-03 18:52:57 UTC  CROP  P19 P19_c02.jpg scan_box=256,2089,406,2165 size=700x355
2026-12-03 18:52:57 UTC  CROP  P19 P19_c03.jpg scan_box=447,2144,768,2217 size=700x159
2026-12-03 18:52:57 UTC  CROP  P19 P19_c04.jpg scan_box=766,2152,1283,2250 size=700x133
2026-12-03 18:54:03 UTC  READINGS  places=5 letters=5 seen_sha256=1cd104aeed03a17b9e43074947b1a5c6516ff53d4771139d05b85c21165f8167
2026-12-03 18:57:39 UTC  CROP  P16 P16_c01.jpg scan_box=1143,1327,1618,1451 size=700x183 on=G03
2026-12-03 18:59:07 UTC  APPLY  places=5 changed=4 page_sha256=dfa97cbbd2bba3836b344c63fe77723310b95c6eeb7198d63acca2d2d91baf85 answers_sha256=a62314940347ed3b0a222e6c8025ecd8cc3c065e1520615948d22906eb6ac675 unknown_commands=0
2026-12-03 18:59:07 UTC  DONE  all conditions hold
2026-12-03 18:59:36 UTC  DONE  all conditions hold
```
