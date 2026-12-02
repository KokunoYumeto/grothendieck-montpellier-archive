# How the run worked: Q12s_01_12_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_01_12_014

Page: cote 12, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 15:56:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:57 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=10
2026-12-02 15:54:45 UTC  CROP  P01 P01_c01.jpg scan_box=295,136,408,212 size=700x471
2026-12-02 15:54:45 UTC  CROP  X01 X01_c01.jpg scan_box=1385,131,1666,226 size=700x237 on=G01
2026-12-02 15:54:45 UTC  CROP  P03 P03_c01.jpg scan_box=1112,313,1197,404 size=654x700
2026-12-02 15:54:46 UTC  CROP  P06 P06_c01.jpg scan_box=1180,486,1407,580 size=700x290
2026-12-02 15:54:46 UTC  CROP  P07 P07_c01.jpg scan_box=1419,490,1627,576 size=700x289
2026-12-02 15:54:46 UTC  CROP  P09 P09_c01.jpg scan_box=668,789,827,891 size=700x449
2026-12-02 15:55:43 UTC  READINGS  places=5 letters=8 seen_sha256=93e9a058f7d3f4aeb6313341f78c61d8aba16a26166254229a5943078e0b5717
2026-12-02 15:56:37 UTC  APPLY  places=5 changed=1 page_sha256=485cd886576fbb6ca658e7481907f19b861822e3df8221caede5336c515128dd answers_sha256=b63e20c37d0067bad11fc5e7b0707009d3f1e7be85a9cb687da76dcabda6507e unknown_commands=0
2026-12-02 15:56:37 UTC  DONE  all conditions hold
```
