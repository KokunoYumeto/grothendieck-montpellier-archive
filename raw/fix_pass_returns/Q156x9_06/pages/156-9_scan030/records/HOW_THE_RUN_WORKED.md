# How the run worked: Q156x9_06_156-9_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_06_156-9_030

Page: cote 156-9, scan 30. Written by tools/done.py from out/progress.log, 2026-12-03 15:05:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: X01 (none (G04 x1.00)).

## The log

```
2026-12-03 15:01:20 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=11
2026-12-03 15:02:20 UTC  CROP  P01 P01_c01.jpg scan_box=219,201,362,271 size=700x343
2026-12-03 15:02:21 UTC  CROP  P02 P02_c01.jpg scan_box=354,207,480,295 size=700x489
2026-12-03 15:02:21 UTC  CROP  P03 P03_c01.jpg scan_box=1227,278,1659,379 size=700x164
2026-12-03 15:02:21 UTC  CROP  P04 P04_c01.jpg scan_box=240,522,685,636 size=700x179
2026-12-03 15:02:21 UTC  CROP  P04 P04_c02.jpg scan_box=695,513,1063,631 size=700x224
2026-12-03 15:02:21 UTC  CROP  P05 P05_c01.jpg scan_box=539,737,1081,854 size=700x151
2026-12-03 15:02:22 UTC  CROP  P07 P07_c01.jpg scan_box=1337,1301,1481,1390 size=700x433
2026-12-03 15:02:22 UTC  CROP  P09 P09_c01.jpg scan_box=884,1866,1520,1964 size=700x108
2026-12-03 15:02:22 UTC  CROP  P10 P10_c01.jpg scan_box=302,2064,650,2177 size=700x227
2026-12-03 15:02:22 UTC  CROP  P11 P11_c01.jpg scan_box=390,2230,478,2318 size=700x700
2026-12-03 15:02:22 UTC  CROP  P13 P13_c01.jpg scan_box=27,645,199,777 size=700x537
2026-12-03 15:02:23 UTC  CROP  P15 P15_c01.jpg scan_box=139,2079,430,2326 size=700x594
2026-12-03 15:03:14 UTC  READINGS  places=11 letters=19 seen_sha256=51d69d88aa495aa61ce6d6988e446aefe5b5cfa4ca96710fde9d03a75f2ea139
2026-12-03 15:04:40 UTC  CROP  P15 P15_c02.jpg scan_box=9,88,352,538 size=534x700 on=G01
2026-12-03 15:05:59 UTC  APPLY  places=11 changed=6 page_sha256=69dc92bc3196d2998bd36162a68769b7f6ef3b1c876329788dfd0ec278a928ef answers_sha256=40c2bf4ac6ac167c147d678e05b875108890a539d5b706e38dcef7f50a6fc2a3 unknown_commands=0
2026-12-03 15:05:59 UTC  DONE  all conditions hold
```
