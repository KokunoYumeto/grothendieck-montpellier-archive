# How the run worked: Q109_02_109_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q109_02_109_007

Page: cote 109, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 19:37:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:29:07 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=11
2026-12-02 19:30:50 UTC  CROP  P02 P02_c01.jpg scan_box=137,103,230,162 size=700x444
2026-12-02 19:30:50 UTC  CROP  P03 P03_c01.jpg scan_box=566,145,803,204 size=700x174
2026-12-02 19:30:50 UTC  CROP  P03 P03_c02.jpg scan_box=123,218,229,337 size=624x700
2026-12-02 19:30:51 UTC  CROP  P04 P04_c01.jpg scan_box=331,330,486,407 size=700x348
2026-12-02 19:30:52 UTC  CROP  P05 P05_c01.jpg scan_box=606,406,728,467 size=700x350
2026-12-02 19:30:52 UTC  CROP  P06 P06_c01.jpg scan_box=981,386,1073,446 size=700x457
2026-12-02 19:30:53 UTC  CROP  P07 P07_c01.jpg scan_box=1073,380,1165,451 size=700x540
2026-12-02 19:30:54 UTC  CROP  P09 P09_c01.jpg scan_box=283,484,699,612 size=700x215
2026-12-02 19:30:54 UTC  CROP  P10 P10_c01.jpg scan_box=460,954,694,1018 size=700x191
2026-12-02 19:30:55 UTC  CROP  P10 P10_c02.jpg scan_box=321,859,466,1133 size=370x700
2026-12-02 19:33:38 UTC  READINGS  places=9 letters=14 seen_sha256=168ab4a6240d07fb0d04c42168c16652c37ea3aaf6462d4ddb434d258889d42a
2026-12-02 19:35:39 UTC  CROP  P10 P10_c03.jpg scan_box=792,594,882,816 size=284x700
2026-12-02 19:37:26 UTC  APPLY  places=9 changed=4 page_sha256=62f036c7ee70dedb622b47e214c097ca49ad2438ea2d38764085dd38b32e92eb answers_sha256=bab5640cd9f45ac94256265ab21b02fb620bc65f30e179eea5cfcfd01f45e54e unknown_commands=0
2026-12-02 19:37:26 UTC  DONE  all conditions hold
```
