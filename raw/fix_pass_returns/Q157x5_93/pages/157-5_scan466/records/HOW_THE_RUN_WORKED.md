# How the run worked: Q157x5_93_157-5_466

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_93_157-5_466

Page: cote 157-5, scan 466. Written by tools/done.py from out/progress.log, 2026-12-03 17:04:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:58:38 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=12
2026-12-03 16:59:34 UTC  CROP  P02 P02_c01.jpg scan_box=661,515,756,665 size=443x700
2026-12-03 16:59:34 UTC  CROP  P02 P02_c02.jpg scan_box=1463,492,1656,649 size=700x569 on=page.jpg
2026-12-03 16:59:35 UTC  CROP  P04 P04_c01.jpg scan_box=832,1299,949,1430 size=625x700
2026-12-03 16:59:35 UTC  CROP  P04 P04_c02.jpg scan_box=1105,1250,1223,1428 size=464x700
2026-12-03 16:59:35 UTC  CROP  P05 P05_c01.jpg scan_box=1107,1495,1199,1583 size=700x670
2026-12-03 16:59:36 UTC  CROP  P07 P07_c01.jpg scan_box=915,1611,1138,1729 size=700x370
2026-12-03 16:59:36 UTC  CROP  P08 P08_c01.jpg scan_box=1505,1575,1663,1684 size=700x483
2026-12-03 16:59:36 UTC  CROP  P09 P09_c01.jpg scan_box=1288,1681,1497,1754 size=700x244
2026-12-03 16:59:36 UTC  CROP  P10 P10_c01.jpg scan_box=702,1954,894,2078 size=700x452
2026-12-03 16:59:37 UTC  CROP  P11 P11_c01.jpg scan_box=1511,2124,1651,2203 size=700x395
2026-12-03 16:59:37 UTC  CROP  P12 P12_c01.jpg scan_box=450,2272,591,2364 size=700x457
2026-12-03 17:00:55 UTC  CROP  P10 P10_c02.jpg scan_box=587,1995,700,2083 size=700x545
2026-12-03 17:01:22 UTC  READINGS  places=9 letters=9 seen_sha256=f0a7b18f564a8249773a0db8338190c77ae3abe18a8f6f4de5f6cee2a167d25f
2026-12-03 17:02:50 UTC  CROP  P02 P02_c03.jpg scan_box=1021,542,1114,612 size=700x527
2026-12-03 17:04:23 UTC  APPLY  places=9 changed=7 page_sha256=d34e97830a980885ed0795ff0f5bd4a6a239413347650a1771a5836a24cc2d30 answers_sha256=d4174f1989abd4ae52d01d678c5da2b54da86b5574f0f007c04a845ad7ec5617 unknown_commands=0
2026-12-03 17:04:23 UTC  DONE  all conditions hold
```
