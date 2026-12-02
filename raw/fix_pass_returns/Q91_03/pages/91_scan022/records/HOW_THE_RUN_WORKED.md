# How the run worked: Q91_03_91_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_03_91_022

Page: cote 91, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 12:46:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:38:42 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=10
2026-12-02 12:39:56 UTC  CROP  P02 P02_c01.jpg scan_box=807,41,1030,142 size=700x317
2026-12-02 12:39:57 UTC  CROP  P03 P03_c01.jpg scan_box=1259,262,1508,348 size=700x242
2026-12-02 12:39:57 UTC  CROP  P04 P04_c01.jpg scan_box=402,372,621,445 size=700x233
2026-12-02 12:39:58 UTC  CROP  P05 P05_c01.jpg scan_box=1305,380,1420,450 size=700x426
2026-12-02 12:39:58 UTC  CROP  P06 P06_c01.jpg scan_box=431,479,694,559 size=700x213
2026-12-02 12:39:59 UTC  CROP  P06 P06_c02.jpg scan_box=715,482,919,565 size=700x285
2026-12-02 12:39:59 UTC  CROP  P06 P06_c03.jpg scan_box=1184,472,1450,564 size=700x242
2026-12-02 12:40:00 UTC  CROP  P07 P07_c01.jpg scan_box=697,591,891,667 size=700x274
2026-12-02 12:40:00 UTC  CROP  P09 P09_c01.jpg scan_box=1454,684,1629,743 size=700x236
2026-12-02 12:40:01 UTC  CROP  P10 P10_c01.jpg scan_box=703,1964,1395,2106 size=700x144
2026-12-02 12:40:01 UTC  CROP  P12 P12_c01.jpg scan_box=172,241,296,453 size=409x700 on=page.jpg
2026-12-02 12:41:26 UTC  CROP  P10 P10_c02.jpg scan_box=690,1645,1036,1757 size=700x227
2026-12-02 12:41:56 UTC  READINGS  places=9 letters=18 seen_sha256=0eb90b3de822610023e68ad3a7b2279e720c4b9ad0c70b1e978e519b9a4b591b
2026-12-02 12:45:21 UTC  APPLY  places=9 changed=3 page_sha256=39c1fe7504ae0fa21b7d4c0b64370a1a39724bd51fa5fd0a5cdab76347f45827 answers_sha256=3cb56b19b07cd1add7b7392749c0791b90440a26ce39a1c10156bc80e5616a3a unknown_commands=0
2026-12-02 12:45:21 UTC  DONE  all conditions hold
2026-12-02 12:46:01 UTC  DONE  all conditions hold
```
