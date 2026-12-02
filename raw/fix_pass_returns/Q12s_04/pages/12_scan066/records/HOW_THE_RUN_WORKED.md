# How the run worked: Q12s_04_12_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_04_12_066

Page: cote 12, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| a letter | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:50:47 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 15:51:57 UTC  CROP  P01 P01_c01.jpg scan_box=261,482,495,565 size=700x248
2026-12-02 15:51:57 UTC  CROP  P01 P01_c02.jpg scan_box=715,474,1190,561 size=700x128
2026-12-02 15:51:58 UTC  CROP  P01 P01_c03.jpg scan_box=1116,440,1641,555 size=700x153
2026-12-02 15:52:44 UTC  READINGS  places=1 letters=2 seen_sha256=3071cc21a18a9a26ec2d71f7c5784f165ca65fb240ec657a5b5de216a6f1c506
2026-12-02 15:53:54 UTC  APPLY  places=1 changed=0 page_sha256=9d316c2c98fb36e2aec4cd40c58023080234685f11ea81fd1c8d22818b87fe13 answers_sha256=750e527e7a85096952b7f2fea13d4c8fda0b4b21759d8dbf2a005d6599719005 unknown_commands=0
2026-12-02 15:53:54 UTC  DONE  all conditions hold
```
