# How the run worked: Q62_04_62_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_04_62_074

Page: cote 62, scan 74. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:03:08 UTC  PLACES  places=5 pictures=1 his=0 placed_by_map=5
2026-12-02 13:03:37 UTC  CROP  P01 P01_c01.jpg scan_box=247,34,330,101 size=700x565
2026-12-02 13:03:38 UTC  CROP  P01 P01_c02.jpg scan_box=415,113,540,241 size=684x700
2026-12-02 13:03:38 UTC  CROP  P02 P02_c01.jpg scan_box=182,288,288,364 size=700x502
2026-12-02 13:03:38 UTC  CROP  P03 P03_c01.jpg scan_box=308,296,405,369 size=700x527
2026-12-02 13:03:39 UTC  CROP  P04 P04_c01.jpg scan_box=437,294,553,362 size=700x410
2026-12-02 13:03:39 UTC  CROP  P05 P05_c01.jpg scan_box=389,453,507,554 size=700x599
2026-12-02 13:03:39 UTC  CROP  P05 P05_c02.jpg scan_box=737,473,849,561 size=700x550
2026-12-02 13:03:40 UTC  CROP  P05 P05_c03.jpg scan_box=939,478,1174,569 size=700x271
2026-12-02 13:03:59 UTC  READINGS  places=5 letters=10 seen_sha256=57e0ef0ade9f74977562a58d5051215ef0970e34bce2f0aa7a1ca920854e524a
2026-12-02 13:04:32 UTC  APPLY  places=5 changed=1 page_sha256=af9efaabdc3a9761a9946081598713f53a0630f89a8c7367a2a0f7b44a01dc7c answers_sha256=6084b142754a8c32cbeeb8cd2460854d0cc8c8e7f1d2c2e1f15dec767cb32a3d unknown_commands=0
2026-12-02 13:04:33 UTC  DONE  all conditions hold
2026-12-02 13:26:54 UTC  DONE  all conditions hold
```
