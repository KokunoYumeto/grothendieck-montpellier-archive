# How the run worked: Q142s_02_142_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_02_142_013

Page: cote 142, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 15:58:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:09 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=10
2026-12-02 15:54:23 UTC  CROP  P01 P01_c01.jpg scan_box=783,167,1084,263 size=700x223
2026-12-02 15:54:24 UTC  CROP  P04 P04_c01.jpg scan_box=744,408,1292,459 size=700x65
2026-12-02 15:54:24 UTC  CROP  P06 P06_c01.jpg scan_box=391,1425,770,1525 size=700x185
2026-12-02 15:54:24 UTC  CROP  P09 P09_c01.jpg scan_box=403,2199,540,2296 size=700x496
2026-12-02 15:54:24 UTC  CROP  P10 P10_c01.jpg scan_box=1025,2142,1147,2254 size=700x643
2026-12-02 15:54:24 UTC  CROP  P12 P12_c01.jpg scan_box=774,7,910,96 size=700x458 on=page.jpg
2026-12-02 15:54:24 UTC  CROP  X01 X01_c01.jpg scan_box=195,603,918,907 size=700x294 on=page.jpg
2026-12-02 15:54:25 UTC  CROP  X01 X01_c02.jpg scan_box=894,579,1677,895 size=700x283 on=page.jpg
2026-12-02 15:56:14 UTC  READINGS  places=6 letters=7 seen_sha256=6fd85caac89c140335dc1a236cc05a0281a527c886a5126bbac3b131eb0d5de3
2026-12-02 15:58:30 UTC  APPLY  places=6 changed=5 page_sha256=75a7ba2cf043892882593aa23383417df9b48e5a60c56ba72edb1729a24a6075 answers_sha256=5a8f90a3cf4e617c6310777cf9866e09c46d99ac0353067476110a2e360f9ea9 unknown_commands=0
2026-12-02 15:58:31 UTC  DONE  all conditions hold
```
