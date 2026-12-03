# How the run worked: Q157x2_56_157-2_278

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_56_157-2_278

Page: cote 157-2, scan 278. Written by tools/done.py from out/progress.log, 2026-12-03 18:15:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:10:30 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=7
2026-12-03 18:11:13 UTC  CROP  P01 P01_c01.jpg scan_box=1308,92,1472,177 size=700x363
2026-12-03 18:11:13 UTC  CROP  P05 P05_c01.jpg scan_box=1024,511,1214,589 size=700x287
2026-12-03 18:11:14 UTC  CROP  P06 P06_c01.jpg scan_box=861,578,949,648 size=700x557
2026-12-03 18:11:14 UTC  CROP  P06 P06_c02.jpg scan_box=1124,646,1351,741 size=700x293
2026-12-03 18:11:14 UTC  CROP  P06 P06_c03.jpg scan_box=1131,817,1287,894 size=700x346
2026-12-03 18:11:14 UTC  CROP  P07 P07_c01.jpg scan_box=1240,1525,1522,1918 size=502x700
2026-12-03 18:12:08 UTC  READINGS  places=4 letters=4 seen_sha256=556f6826a67b9070b7dafa96f8282bc4fecaaeee4f55996e79c81900a7e6a94d
2026-12-03 18:13:19 UTC  CROP  P06 P06_c04.jpg scan_box=1010,951,1073,1009 size=700x644
2026-12-03 18:15:40 UTC  APPLY  places=4 changed=4 page_sha256=80158ce15d9985eac9eb42b583f4138bb250ddbec7afec5b693d389ba23c776c answers_sha256=b19f19ae1b46a55dde68d946e439d52a3c319f07fad0805e928d8c131fb70cf8 unknown_commands=0
2026-12-03 18:15:40 UTC  DONE  all conditions hold
```
