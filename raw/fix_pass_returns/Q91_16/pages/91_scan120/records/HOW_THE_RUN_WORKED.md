# How the run worked: Q91_16_91_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_16_91_120

Page: cote 91, scan 120. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:01:04 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=5
2026-12-02 13:02:05 UTC  CROP  P01 P01_c01.jpg scan_box=1263,12,1326,56 size=700x489
2026-12-02 13:02:06 UTC  CROP  P02 P02_c01.jpg scan_box=485,433,760,545 size=700x285
2026-12-02 13:02:06 UTC  CROP  P02 P02_c02.jpg scan_box=953,424,1273,549 size=700x273
2026-12-02 13:02:06 UTC  CROP  P02 P02_c03.jpg scan_box=1769,439,2091,558 size=700x259
2026-12-02 13:02:06 UTC  CROP  P02 P02_c04.jpg scan_box=1782,586,2077,708 size=700x289
2026-12-02 13:02:06 UTC  CROP  P03 P03_c01.jpg scan_box=369,582,882,689 size=700x146
2026-12-02 13:02:07 UTC  CROP  P04 P04_c01.jpg scan_box=518,699,750,799 size=700x302
2026-12-02 13:02:07 UTC  CROP  P04 P04_c02.jpg scan_box=1729,878,2044,980 size=700x227
2026-12-02 13:02:07 UTC  CROP  P05 P05_c01.jpg scan_box=1021,1113,1447,1249 size=700x223
2026-12-02 13:02:07 UTC  CROP  P05 P05_c02.jpg scan_box=1462,1136,1679,1251 size=700x371
2026-12-02 13:03:19 UTC  READINGS  places=5 letters=10 seen_sha256=297172681537bd41d95fdd84e32ed7ce2c9b17cd6a0f62ad798f0c3e25896edd
2026-12-02 13:05:53 UTC  APPLY  places=5 changed=5 page_sha256=31bff4591e443579373b978c7cdd2bf8dbe18c66bf2a13a579264b7199314d4a answers_sha256=89aac80d822f58dc4ee15b25e43fbbaa80b7975a0daa3b763b55914b8245213f unknown_commands=0
2026-12-02 13:05:53 UTC  DONE  all conditions hold
2026-12-02 13:23:02 UTC  DONE  all conditions hold
```
