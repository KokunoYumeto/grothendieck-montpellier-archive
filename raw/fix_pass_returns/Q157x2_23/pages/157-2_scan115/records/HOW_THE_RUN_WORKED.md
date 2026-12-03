# How the run worked: Q157x2_23_157-2_115

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_23_157-2_115

Page: cote 157-2, scan 115. Written by tools/done.py from out/progress.log, 2026-12-03 15:51:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:32 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=19
2026-12-03 15:38:01 UTC  CROP  P01 P01_c01.jpg scan_box=331,99,394,162 size=700x700
2026-12-03 15:38:01 UTC  CROP  P02 P02_c01.jpg scan_box=417,82,881,159 size=700x116
2026-12-03 15:38:01 UTC  CROP  P03 P03_c01.jpg scan_box=199,171,419,273 size=700x325
2026-12-03 15:38:01 UTC  CROP  P04 P04_c01.jpg scan_box=838,141,1082,238 size=700x278
2026-12-03 15:38:02 UTC  CROP  P06 P06_c01.jpg scan_box=544,346,629,409 size=700x519
2026-12-03 15:38:02 UTC  CROP  P07 P07_c01.jpg scan_box=827,453,957,548 size=700x512
2026-12-03 15:38:02 UTC  CROP  P08 P08_c01.jpg scan_box=820,562,954,663 size=700x528
2026-12-03 15:38:02 UTC  CROP  P09 P09_c01.jpg scan_box=633,661,823,761 size=700x368
2026-12-03 15:38:03 UTC  CROP  P10 P10_c01.jpg scan_box=483,1081,598,1156 size=700x457
2026-12-03 15:38:03 UTC  CROP  P11 P11_c01.jpg scan_box=709,1016,1142,1130 size=700x184
2026-12-03 15:38:03 UTC  CROP  P13 P13_c01.jpg scan_box=1108,1263,1189,1341 size=700x674
2026-12-03 15:38:03 UTC  CROP  P14 P14_c01.jpg scan_box=996,1453,1127,1575 size=700x652
2026-12-03 15:38:04 UTC  CROP  P16 P16_c01.jpg scan_box=252,1890,371,1973 size=700x488
2026-12-03 15:38:04 UTC  CROP  P18 P18_c01.jpg scan_box=886,2082,1161,2191 size=700x277
2026-12-03 15:38:04 UTC  CROP  P19 P19_c01.jpg scan_box=1223,2078,1340,2163 size=700x509
2026-12-03 15:39:33 UTC  READINGS  places=15 letters=15 seen_sha256=34f4e9a3d165d9cef412c99152d458a83e62da2e044c9b6275ab2752580abdbc
2026-12-03 15:41:07 UTC  CROP  X01 X01_c01.jpg scan_box=420,421,685,511 size=700x238 on=G01
2026-12-03 15:42:39 UTC  APPLY  places=15 changed=13 page_sha256=d35481477f4b861156c7065ce073f40cd9bf4f29d732728309dd90b3deaf2a68 answers_sha256=09894366660a41520b093c2c36dc0bd6366666b07fc4489d815ee45e6726edcd unknown_commands=0
2026-12-03 15:42:39 UTC  DONE  all conditions hold
2026-12-03 15:51:59 UTC  DONE  all conditions hold
```
