# How the run worked: Q157x5a_12_157-5_588

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_12_157-5_588

Page: cote 157-5, scan 588. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:47:15 UTC  PLACES  places=3 pictures=2 his=0 placed_by_map=3
2026-12-03 15:48:17 UTC  CROP  P01 P01_c01.jpg scan_box=556,96,1097,340 size=700x316
2026-12-03 15:48:18 UTC  CROP  P01 P01_c02.jpg scan_box=278,1171,910,1428 size=700x285
2026-12-03 15:48:18 UTC  CROP  P01 P01_c03.jpg scan_box=1018,1199,1664,1428 size=700x248
2026-12-03 15:48:18 UTC  CROP  P02 P02_c01.jpg scan_box=1106,2094,1548,2199 size=700x166 on=page.jpg
2026-12-03 15:48:18 UTC  CROP  P03 P03_c01.jpg scan_box=1302,1984,1552,2052 size=700x190
2026-12-03 15:49:40 UTC  READINGS  places=3 letters=3 seen_sha256=68317e445fd67070923eb68c56577a2fda893ff5e64c131f96429ebb699abd84
2026-12-03 15:53:09 UTC  APPLY  places=3 changed=3 page_sha256=000cb7454c7975a8530d5383f9d6f117093e74a4e32ace78aa40fbddf197efff answers_sha256=3d24dd6d9e94d32ab40c05134e50355693128ffa0fa264d191997498709ca827 unknown_commands=0
2026-12-03 15:53:09 UTC  DONE  all conditions hold
2026-12-03 16:00:43 UTC  DONE  all conditions hold
```
