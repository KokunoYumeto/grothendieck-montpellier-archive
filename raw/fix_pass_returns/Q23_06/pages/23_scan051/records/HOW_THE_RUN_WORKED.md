# How the run worked: Q23_06_23_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_06_23_051

Page: cote 23, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 19:42:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:29:52 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=6
2026-12-02 19:30:19 UTC  CROP  P01 P01_c01.jpg scan_box=137,256,356,340 size=700x268
2026-12-02 19:30:19 UTC  CROP  P02 P02_c01.jpg scan_box=709,267,1011,395 size=700x297
2026-12-02 19:30:20 UTC  CROP  P03 P03_c01.jpg scan_box=921,333,1015,402 size=700x514
2026-12-02 19:30:20 UTC  CROP  P04 P04_c01.jpg scan_box=205,354,331,455 size=700x561
2026-12-02 19:30:21 UTC  CROP  P04 P04_c02.jpg scan_box=255,463,411,644 size=603x700
2026-12-02 19:30:21 UTC  CROP  P05 P05_c01.jpg scan_box=446,707,578,775 size=700x361
2026-12-02 19:30:22 UTC  CROP  P06 P06_c01.jpg scan_box=580,701,826,790 size=700x253
2026-12-02 19:30:58 UTC  READINGS  places=6 letters=10 seen_sha256=d519de3d7db55dc9261606d072c277807bdd5d205d2b5797e57a2b3b848e52e6
2026-12-02 19:31:39 UTC  APPLY  places=6 changed=2 page_sha256=c70ba008277c8b1e92bcc24767d36c3ed1fb782d6cbd96bc57fd0f31b182b40b answers_sha256=ba7fb24dc821acf0884c16d4f7451d5a12d44d33185ed7d8c0f7d25101485c9d unknown_commands=0
2026-12-02 19:31:40 UTC  DONE  all conditions hold
2026-12-02 19:42:14 UTC  DONE  all conditions hold
```
