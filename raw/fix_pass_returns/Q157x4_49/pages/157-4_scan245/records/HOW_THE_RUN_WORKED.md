# How the run worked: Q157x4_49_157-4_245

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_49_157-4_245

Page: cote 157-4, scan 245. Written by tools/done.py from out/progress.log, 2026-12-03 15:23:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:17 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=18
2026-12-03 15:18:20 UTC  CROP  P02 P02_c01.jpg scan_box=1470,86,1661,180 size=700x345
2026-12-03 15:18:20 UTC  CROP  P03 P03_c01.jpg scan_box=798,236,909,315 size=700x498
2026-12-03 15:18:20 UTC  CROP  P04 P04_c01.jpg scan_box=1437,254,1663,333 size=700x245
2026-12-03 15:18:21 UTC  CROP  P05 P05_c01.jpg scan_box=616,396,732,474 size=700x471
2026-12-03 15:18:21 UTC  CROP  P07 P07_c01.jpg scan_box=992,542,1051,652 size=375x700
2026-12-03 15:18:21 UTC  CROP  P08 P08_c01.jpg scan_box=437,648,564,739 size=700x502
2026-12-03 15:18:21 UTC  CROP  P12 P12_c01.jpg scan_box=289,1458,565,1579 size=700x307
2026-12-03 15:18:22 UTC  CROP  P14 P14_c01.jpg scan_box=256,1671,388,1740 size=700x366
2026-12-03 15:18:22 UTC  CROP  P15 P15_c01.jpg scan_box=616,1615,759,1739 size=700x607
2026-12-03 15:18:22 UTC  CROP  P17 P17_c01.jpg scan_box=294,2103,669,2208 size=700x196 on=page.jpg
2026-12-03 15:18:22 UTC  CROP  P18 P18_c01.jpg scan_box=1439,2108,1586,2184 size=700x362
2026-12-03 15:18:22 UTC  CROP  P19 P19_c01.jpg scan_box=15,2044,418,2347 size=700x526 on=page.jpg
2026-12-03 15:20:37 UTC  READINGS  places=12 letters=12 seen_sha256=932e213f7a4dc5e183bef98ddfe96cbc28abc33519c5c3cb210529bf8625e62d
2026-12-03 15:22:11 UTC  CROP  P19 P19_c02.jpg scan_box=123,2163,382,2343 size=700x486 on=page.jpg
2026-12-03 15:23:38 UTC  APPLY  places=12 changed=8 page_sha256=d14b2626772b24e2b04e421a939953ba887f02d94b8d29d343765a53531132e9 answers_sha256=e3c6450e276b25b20b9b2b095a53a28bd1e6eee15baf0d3b064858bc7a585f3b unknown_commands=0
2026-12-03 15:23:38 UTC  DONE  all conditions hold
```
