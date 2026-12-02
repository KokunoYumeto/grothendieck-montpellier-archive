# How the run worked: Q128_04_128_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_04_128_019

Page: cote 128, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 19:19:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:17:43 UTC  PLACES  places=3 pictures=3 his=0 placed_by_map=6
2026-12-02 19:18:07 UTC  CROP  P01 P01_c01.jpg scan_box=277,37,344,143 size=442x700
2026-12-02 19:18:07 UTC  CROP  P05 P05_c01.jpg scan_box=445,852,631,972 size=700x452
2026-12-02 19:18:07 UTC  CROP  P06 P06_c01.jpg scan_box=606,986,836,1083 size=700x295
2026-12-02 19:18:07 UTC  CROP  P03 P03_c01.jpg scan_box=336,374,631,493 size=700x282 on=page.jpg
2026-12-02 19:18:19 UTC  READINGS  places=3 letters=6 seen_sha256=bde6021f8cfce95a09d17ffccba1a307a0ef6920ba9f3f431e9aa951af0df74c
2026-12-02 19:18:40 UTC  CROP  X01 X01_c01.jpg scan_box=1053,824,1184,926 size=700x545 on=G03
2026-12-02 19:19:09 UTC  APPLY  places=3 changed=0 page_sha256=c9a657098136e5d01fad82e7fc6be4c41a0411e98bfc67f8daf9659e17247e60 answers_sha256=baace9ed29973244d8aa09d660b0a65aa387783701c7d2d935b4c12d3e59a6f5 unknown_commands=0
2026-12-02 19:19:10 UTC  DONE  all conditions hold
```
