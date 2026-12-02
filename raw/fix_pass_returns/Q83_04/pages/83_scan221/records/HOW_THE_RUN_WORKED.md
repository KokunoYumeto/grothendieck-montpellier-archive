# How the run worked: Q83_04_83_221

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_04_83_221

Page: cote 83, scan 221. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:17:22 UTC  PLACES  places=3 pictures=3 his=0 placed_by_map=3
2026-12-02 13:18:16 UTC  CROP  P01 P01_c01.jpg scan_box=59,80,481,326 size=700x408
2026-12-02 13:18:16 UTC  CROP  P02 P02_c01.jpg scan_box=71,356,125,437 size=467x700
2026-12-02 13:18:16 UTC  CROP  P02 P02_c02.jpg scan_box=64,434,310,678 size=700x694
2026-12-02 13:18:16 UTC  CROP  P03 P03_c01.jpg scan_box=162,922,383,1121 size=700x630
2026-12-02 13:18:16 UTC  CROP  P03 P03_c02.jpg scan_box=525,912,692,1000 size=700x369
2026-12-02 13:18:17 UTC  CROP  P03 P03_c03.jpg scan_box=784,887,1151,972 size=700x162
2026-12-02 13:18:17 UTC  CROP  P03 P03_c04.jpg scan_box=1251,880,1411,978 size=700x429
2026-12-02 13:19:33 UTC  READINGS  places=3 letters=6 seen_sha256=d7f4c3a429cf6748f790393068c1f344c950819e26f5468547ff045d9c08f61a
2026-12-02 13:21:09 UTC  CROP  X01 X01_c01.jpg scan_box=760,450,842,614 size=350x700 on=G02
2026-12-02 13:21:09 UTC  CROP  X02 X02_c01.jpg scan_box=808,623,858,745 size=287x700 on=G02
2026-12-02 13:23:39 UTC  APPLY  places=3 changed=4 page_sha256=6a7ff2a6158007275fb2b0f894e705c859604a0bea7deb4ff12390cc8f84ebf8 answers_sha256=72afdbf5a71aca61f647d80a440dc4591a625fe94a42acede2cc4571d58d2a24 unknown_commands=0
2026-12-02 13:23:39 UTC  DONE  all conditions hold
2026-12-02 13:26:17 UTC  DONE  all conditions hold
```
