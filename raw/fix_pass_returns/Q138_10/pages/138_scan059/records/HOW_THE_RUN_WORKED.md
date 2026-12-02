# How the run worked: Q138_10_138_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_10_138_059

Page: cote 138, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:46:51 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=16
2026-12-02 12:47:35 UTC  CROP  P01 P01_c01.jpg scan_box=564,51,888,268 size=700x469
2026-12-02 12:47:35 UTC  CROP  P01 P01_c02.jpg scan_box=924,85,1213,270 size=700x448
2026-12-02 12:47:35 UTC  CROP  P01 P01_c03.jpg scan_box=1183,84,1477,275 size=700x455
2026-12-02 12:47:36 UTC  CROP  P02 P02_c01.jpg scan_box=1285,263,1366,399 size=417x700
2026-12-02 12:47:36 UTC  CROP  P03 P03_c01.jpg scan_box=286,377,496,497 size=700x400
2026-12-02 12:47:36 UTC  CROP  P05 P05_c01.jpg scan_box=355,632,438,778 size=398x700
2026-12-02 12:47:36 UTC  CROP  P06 P06_c01.jpg scan_box=550,653,749,783 size=700x457
2026-12-02 12:47:37 UTC  CROP  P08 P08_c01.jpg scan_box=571,916,942,1031 size=700x217
2026-12-02 12:47:37 UTC  CROP  P11 P11_c01.jpg scan_box=280,1347,643,1447 size=700x193
2026-12-02 12:47:37 UTC  CROP  P12 P12_c01.jpg scan_box=436,1512,692,1637 size=700x342
2026-12-02 12:47:37 UTC  CROP  P15 P15_c01.jpg scan_box=730,1979,806,2045 size=700x608
2026-12-02 12:48:33 UTC  READINGS  places=9 letters=18 seen_sha256=9ec9cf819b57dc7eefaf6d3301a27774b30e183e136ea91f1dba8ea3c98bfa03
2026-12-02 12:49:56 UTC  APPLY  places=9 changed=4 page_sha256=2505062b0a1846682e1a45788a8279e46469e45d1d7f29826a5adafa1425ee12 answers_sha256=005d6217e05fb9841acc485a3300cd5cdbeb6c80b93b8d6cff1155c4ff7d2c65 unknown_commands=0
2026-12-02 12:49:56 UTC  DONE  all conditions hold
2026-12-02 13:23:42 UTC  APPLY  places=9 changed=4 page_sha256=2505062b0a1846682e1a45788a8279e46469e45d1d7f29826a5adafa1425ee12 answers_sha256=2f31c9025205c390add49d46f192c44f788a889419e5507429e799be7b230c1e unknown_commands=0
2026-12-02 13:23:42 UTC  DONE  all conditions hold
2026-12-02 13:26:28 UTC  DONE  all conditions hold
```
