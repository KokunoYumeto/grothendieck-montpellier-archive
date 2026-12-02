# How the run worked: Q14_01_14_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_01_14_045

Page: cote 14, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 13:25:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 6 |
| kept, without a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:55:16 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=23
2026-12-02 12:56:47 UTC  CROP  P07 P07_c01.jpg scan_box=1434,460,1542,509 size=700x318
2026-12-02 12:56:47 UTC  CROP  P08 P08_c01.jpg scan_box=462,564,662,610 size=700x161
2026-12-02 12:56:47 UTC  CROP  P09 P09_c01.jpg scan_box=1013,680,1071,724 size=700x531
2026-12-02 12:56:48 UTC  CROP  P10 P10_c01.jpg scan_box=426,734,485,776 size=700x498
2026-12-02 12:56:48 UTC  CROP  P19 P19_c01.jpg scan_box=269,1591,374,1651 size=700x400
2026-12-02 12:56:48 UTC  CROP  P19 P19_c02.jpg scan_box=369,1594,512,1657 size=700x308
2026-12-02 12:56:48 UTC  CROP  P21 P21_c01.jpg scan_box=1044,1827,1106,1878 size=700x576
2026-12-02 12:56:49 UTC  CROP  P23 P23_c01.jpg scan_box=1046,1871,1145,1921 size=700x354
2026-12-02 12:57:17 UTC  READINGS  places=14 letters=28 seen_sha256=bff0864486e9a8628177ad6ba3dafeb74c7ecc4497647d387db9916af31cab10
2026-12-02 12:59:05 UTC  APPLY  places=14 changed=1 page_sha256=b4d522fa38fb8489074e6d7a440f4bcb1f32d4756b3baa148fa4ba72b0f1304a answers_sha256=043ba3e76bb34dcb36219d8a8edcd0cdfff6acc771eb6162a539817384f6801f unknown_commands=0
2026-12-02 12:59:05 UTC  DONE  all conditions hold
2026-12-02 13:25:02 UTC  DONE  all conditions hold
```
