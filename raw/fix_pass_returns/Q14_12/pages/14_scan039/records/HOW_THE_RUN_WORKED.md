# How the run worked: Q14_12_14_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_12_14_039

Page: cote 14, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:49:39 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=9
2026-12-02 12:50:16 UTC  CROP  P01 P01_c01.jpg scan_box=773,81,896,142 size=700x347
2026-12-02 12:50:17 UTC  CROP  P01 P01_c02.jpg scan_box=959,83,1115,150 size=700x301
2026-12-02 12:50:17 UTC  CROP  P02 P02_c01.jpg scan_box=458,200,595,268 size=700x347
2026-12-02 12:50:17 UTC  CROP  P02 P02_c02.jpg scan_box=753,197,1122,266 size=700x131
2026-12-02 12:50:17 UTC  CROP  P03 P03_c01.jpg scan_box=1265,411,1419,484 size=700x332
2026-12-02 12:50:18 UTC  CROP  P03 P03_c02.jpg scan_box=234,566,366,648 size=700x435
2026-12-02 12:50:18 UTC  CROP  P04 P04_c01.jpg scan_box=521,633,1108,743 size=700x131
2026-12-02 12:50:18 UTC  CROP  P04 P04_c02.jpg scan_box=1122,628,1668,738 size=700x141
2026-12-02 12:50:18 UTC  CROP  P05 P05_c01.jpg scan_box=960,755,1087,805 size=700x276
2026-12-02 12:50:19 UTC  CROP  P06 P06_c01.jpg scan_box=825,861,1078,935 size=700x205
2026-12-02 12:50:19 UTC  CROP  P09 P09_c01.jpg scan_box=937,1555,1189,1630 size=700x208
2026-12-02 12:50:49 UTC  READINGS  places=7 letters=14 seen_sha256=55d55e21a3b3f0c85e1a77c67b72050e18b297468f91dd5e42c62b6e732a750f
2026-12-02 12:52:42 UTC  APPLY  places=7 changed=2 page_sha256=28317935cd6e8126d1c417f48304455bcf384d887a93415b509e0d5d5c395c4c answers_sha256=54539ef909ad8bf27b6cabf4eec4e4660cc7e3ac4e82887d57a4bacb05d637af unknown_commands=0
2026-12-02 12:52:42 UTC  DONE  all conditions hold
2026-12-02 13:05:53 UTC  DONE  all conditions hold
```
