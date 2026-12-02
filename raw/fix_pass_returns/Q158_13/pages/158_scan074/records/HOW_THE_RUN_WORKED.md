# How the run worked: Q158_13_158_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_13_158_074

Page: cote 158, scan 74. Written by tools/done.py from out/progress.log, 2026-12-02 19:43:58 UTC.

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
| a letter | 2 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:24:31 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=4
2026-12-02 19:25:16 UTC  CROP  P01 P01_c01.jpg scan_box=374,698,513,796 size=700x494
2026-12-02 19:25:17 UTC  CROP  P01 P01_c02.jpg scan_box=669,679,790,779 size=700x579
2026-12-02 19:25:17 UTC  CROP  P02 P02_c01.jpg scan_box=156,1236,311,1466 size=472x700
2026-12-02 19:25:18 UTC  CROP  P03 P03_c01.jpg scan_box=1021,1690,1354,1896 size=700x433 on=G01
2026-12-02 19:25:19 UTC  CROP  P03 P03_c02.jpg scan_box=961,1961,1073,2067 size=700x662
2026-12-02 19:25:20 UTC  CROP  P04 P04_c01.jpg scan_box=1230,2078,1684,2263 size=700x285
2026-12-02 19:25:20 UTC  CROP  P05 P05_c01.jpg scan_box=39,2260,172,2352 size=700x484
2026-12-02 19:25:21 UTC  CROP  P05 P05_c02.jpg scan_box=334,2105,769,2243 size=700x222 on=G01
2026-12-02 19:26:06 UTC  READINGS  places=5 letters=9 seen_sha256=a3e4b67dec845f81afd1c708cbd6f5935d8c3be374c11f56469084d207505fb1
2026-12-02 19:27:10 UTC  CROP  P01 P01_c03.jpg scan_box=546,984,703,1133 size=700x664
2026-12-02 19:28:13 UTC  APPLY  places=5 changed=1 page_sha256=d35d390201add1fa53a30c41681fffb9ebf93d8fc1fb411cc9fc90f5a49e6b5d answers_sha256=c3a47072b2e8859d59b41f5814a4a225246665816d611e8e681442e4da1a1517 unknown_commands=0
2026-12-02 19:28:13 UTC  DONE  all conditions hold
2026-12-02 19:43:58 UTC  DONE  all conditions hold
```
