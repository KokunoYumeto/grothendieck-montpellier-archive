# How the run worked: Q157x5a_04_157-5_545

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_04_157-5_545

Page: cote 157-5, scan 545. Written by tools/done.py from out/progress.log, 2026-12-03 18:34:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:30:15 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=24
2026-12-03 18:30:43 UTC  CROP  P01 P01_c01.jpg scan_box=1176,81,1284,163 size=700x531
2026-12-03 18:30:43 UTC  CROP  P04 P04_c01.jpg scan_box=715,604,836,699 size=700x550
2026-12-03 18:30:44 UTC  CROP  P08 P08_c01.jpg scan_box=363,976,673,1079 size=700x233
2026-12-03 18:30:44 UTC  CROP  P09 P09_c01.jpg scan_box=877,1043,1453,1170 size=700x154
2026-12-03 18:30:44 UTC  CROP  P10 P10_c01.jpg scan_box=281,1170,587,1300 size=700x297
2026-12-03 18:30:44 UTC  CROP  P13 P13_c01.jpg scan_box=262,1516,563,1656 size=700x326
2026-12-03 18:30:44 UTC  CROP  P22 P22_c01.jpg scan_box=312,2242,712,2345 size=700x180
2026-12-03 18:31:37 UTC  READINGS  places=7 letters=7 seen_sha256=f0f22cf4e438da87135a597979765e0d99e0dc08da2d8745a8f3a18c0b0b9b03
2026-12-03 18:34:05 UTC  APPLY  places=7 changed=4 page_sha256=9e0d1fe86303e3e8406644973ad32085ab9a71a00393ff6f0e199ed0b38f0629 answers_sha256=374e883b914c27abc1c9c9c2a245007ead4ebbafa396662979e45dfaf169802c unknown_commands=0
2026-12-03 18:34:05 UTC  DONE  all conditions hold
```
