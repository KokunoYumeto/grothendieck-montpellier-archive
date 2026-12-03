# How the run worked: Q157x5_13_157-5_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_13_157-5_068

Page: cote 157-5, scan 68. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:32 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=24
2026-12-03 15:51:01 UTC  CROP  P03 P03_c01.jpg scan_box=548,340,773,469 size=700x401
2026-12-03 15:51:02 UTC  CROP  P03 P03_c02.jpg scan_box=1417,326,1649,445 size=700x359
2026-12-03 15:51:02 UTC  CROP  P06 P06_c01.jpg scan_box=1202,734,1642,883 size=700x237 on=page.jpg
2026-12-03 15:51:02 UTC  CROP  P06 P06_c02.jpg scan_box=336,840,933,932 size=700x108
2026-12-03 15:51:03 UTC  CROP  P09 P09_c01.jpg scan_box=678,1224,906,1337 size=700x347
2026-12-03 15:51:03 UTC  CROP  P12 P12_c01.jpg scan_box=1372,1490,1515,1582 size=700x450
2026-12-03 15:51:03 UTC  CROP  P15 P15_c01.jpg scan_box=1256,1568,1677,1683 size=700x191 on=G04
2026-12-03 15:51:03 UTC  CROP  P19 P19_c01.jpg scan_box=1119,2053,1331,2115 size=700x205
2026-12-03 15:51:04 UTC  CROP  P23 P23_c01.jpg scan_box=335,2224,900,2307 size=700x103
2026-12-03 15:51:04 UTC  CROP  P25 P25_c01.jpg scan_box=331,547,815,902 size=700x513 on=page.jpg
2026-12-03 15:51:04 UTC  CROP  P25 P25_c02.jpg scan_box=15,1074,427,1565 size=587x700 on=page.jpg
2026-12-03 15:53:05 UTC  READINGS  places=8 letters=8 seen_sha256=6aa45a82d8946e9f337dad5048a0416bc654280c875dcc5eaf47e9e8c81428bb
2026-12-03 15:58:08 UTC  APPLY  places=8 changed=8 page_sha256=f13a5b29976172c6f7dc4a1e3ee972787b28b9fc0fd4f51b44b78425189d6637 answers_sha256=ae025272c01faa473239e4ff120678a5f3fb9d8661d44204944e0f84422c2d41 unknown_commands=0
2026-12-03 15:58:08 UTC  DONE  all conditions hold
2026-12-03 16:06:30 UTC  DONE  all conditions hold
```
