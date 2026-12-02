# How the run worked: Q25_01_25_135

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_01_25_135

Page: cote 25, scan 135. Written by tools/done.py from out/progress.log, 2026-12-02 19:36:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: X01 (none (G02 x1.00)).

## The log

```
2026-12-02 19:24:43 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=11
2026-12-02 19:25:59 UTC  CROP  P01 P01_c01.jpg scan_box=1012,490,1108,542 size=700x379
2026-12-02 19:26:00 UTC  CROP  P02 P02_c01.jpg scan_box=1167,563,1246,612 size=700x434
2026-12-02 19:26:00 UTC  CROP  P04 P04_c01.jpg scan_box=1098,633,1162,686 size=700x580
2026-12-02 19:26:00 UTC  CROP  P05 P05_c01.jpg scan_box=947,701,1108,757 size=700x243
2026-12-02 19:26:01 UTC  CROP  P06 P06_c01.jpg scan_box=1322,704,1482,758 size=700x236
2026-12-02 19:26:02 UTC  CROP  P09 P09_c01.jpg scan_box=690,1500,906,1558 size=700x188
2026-12-02 19:26:02 UTC  CROP  P10 P10_c01.jpg scan_box=1184,1565,1240,1621 size=700x700
2026-12-02 19:26:03 UTC  CROP  P12 P12_c01.jpg scan_box=1264,87,1525,183 size=700x257
2026-12-02 19:28:24 UTC  READINGS  places=7 letters=12 seen_sha256=f8fb3539cd2ddca8e226ffa3da208c20ae02293f152f82c1957fa24fd0602e9e
2026-12-02 19:31:02 UTC  CROP  X02 X02_c01.jpg scan_box=769,1576,867,1625 size=700x350 on=G04
2026-12-02 19:35:58 UTC  APPLY  places=7 changed=7 page_sha256=00daeacbe0cc841d26bc758ba8af0d1ac0d0e021c281d74696f8552dd7160602 answers_sha256=1cc991a139525c7f3321ddb78c04209543555831b4e4ca8cb2710002aa5a27bf unknown_commands=0
2026-12-02 19:35:58 UTC  DONE  all conditions hold
2026-12-02 19:36:34 UTC  DONE  all conditions hold
```
