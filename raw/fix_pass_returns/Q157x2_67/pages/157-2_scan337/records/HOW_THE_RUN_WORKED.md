# How the run worked: Q157x2_67_157-2_337

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_67_157-2_337

Page: cote 157-2, scan 337. Written by tools/done.py from out/progress.log, 2026-12-03 17:34:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: P01 (none (G01 x1.00)).

## The log

```
2026-12-03 17:28:21 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=11
2026-12-03 17:29:39 UTC  CROP  P02 P02_c01.jpg scan_box=613,51,708,120 size=700x508
2026-12-03 17:29:40 UTC  CROP  P03 P03_c01.jpg scan_box=426,119,505,187 size=700x603
2026-12-03 17:29:40 UTC  CROP  P05 P05_c01.jpg scan_box=680,462,1002,571 size=700x237
2026-12-03 17:29:41 UTC  CROP  P05 P05_c02.jpg scan_box=1103,474,1319,593 size=700x386
2026-12-03 17:29:41 UTC  CROP  P07 P07_c01.jpg scan_box=266,934,358,1016 size=700x624
2026-12-03 17:29:42 UTC  CROP  P09 P09_c01.jpg scan_box=615,1068,766,1163 size=700x440
2026-12-03 17:29:42 UTC  CROP  P10 P10_c01.jpg scan_box=1045,1399,1240,1481 size=700x294
2026-12-03 17:29:43 UTC  CROP  P11 P11_c01.jpg scan_box=844,1492,986,1569 size=700x380
2026-12-03 17:29:43 UTC  CROP  X01 X01_c01.jpg scan_box=1171,642,1359,716 size=700x276 on=G02
2026-12-03 17:29:44 UTC  CROP  X02 X02_c01.jpg scan_box=742,906,943,1017 size=700x387 on=G03
2026-12-03 17:31:24 UTC  READINGS  places=8 letters=8 seen_sha256=6d82d7b7604644de9d662b0855127a68bdc27eb710a2c64d126f37084912de84
2026-12-03 17:34:54 UTC  APPLY  places=8 changed=6 page_sha256=9f81124a871501e3f4f5380f367f1f7da22c131d8ca89ef38f017d2fc632b7d2 answers_sha256=7863821cf855ec5de4494d5799d6e61704a33a90c4e5af260be772fbb9647e0f unknown_commands=0
2026-12-03 17:34:55 UTC  DONE  all conditions hold
```
