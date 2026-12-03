# How the run worked: Q157x2_74_157-2_371

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_74_157-2_371

Page: cote 157-2, scan 371. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:57:53 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=13
2026-12-03 15:58:47 UTC  CROP  P01 P01_c01.jpg scan_box=665,37,761,101 size=700x467
2026-12-03 15:58:47 UTC  CROP  P02 P02_c01.jpg scan_box=1508,101,1593,178 size=700x634
2026-12-03 15:58:48 UTC  CROP  P03 P03_c01.jpg scan_box=612,253,1068,354 size=700x155
2026-12-03 15:58:48 UTC  CROP  P03 P03_c02.jpg scan_box=1286,236,1634,319 size=700x167
2026-12-03 15:58:48 UTC  CROP  P04 P04_c01.jpg scan_box=1199,286,1381,373 size=700x335
2026-12-03 15:58:48 UTC  CROP  P05 P05_c01.jpg scan_box=259,385,360,493 size=655x700
2026-12-03 15:58:48 UTC  CROP  P09 P09_c01.jpg scan_box=833,993,1204,1080 size=700x164
2026-12-03 15:59:58 UTC  CROP  P03 P03_c03.jpg scan_box=1518,247,1611,306 size=700x444
2026-12-03 16:00:50 UTC  READINGS  places=6 letters=6 seen_sha256=29c8e6fef44b6b0d325fe8b8a77adda4040ae93d11654b58036b5f0d60b04188
2026-12-03 16:03:04 UTC  APPLY  places=6 changed=5 page_sha256=1ab2543e41caaf34c566f9cc321499e915d118f3cda8f01617252d5fbe55b6dd answers_sha256=2a9306dc6863591f5230b802e217d77a65482797df3d1d19331f19d0d08bbc9e unknown_commands=0
2026-12-03 16:03:04 UTC  DONE  all conditions hold
```
