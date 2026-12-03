# How the run worked: Q157x1_25_157-1_128

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_25_157-1_128

Page: cote 157-1, scan 128. Written by tools/done.py from out/progress.log, 2026-12-03 15:46:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:44 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=11
2026-12-03 15:41:38 UTC  CROP  P01 P01_c01.jpg scan_box=262,57,362,129 size=700x504
2026-12-03 15:41:39 UTC  CROP  P02 P02_c01.jpg scan_box=650,230,815,292 size=700x263
2026-12-03 15:41:39 UTC  CROP  P06 P06_c01.jpg scan_box=936,300,1066,358 size=700x312
2026-12-03 15:41:39 UTC  CROP  P07 P07_c01.jpg scan_box=25,397,112,470 size=700x587
2026-12-03 15:41:40 UTC  CROP  P09 P09_c01.jpg scan_box=183,539,256,615 size=672x700
2026-12-03 15:41:40 UTC  CROP  P11 P11_c01.jpg scan_box=310,711,479,825 size=700x472
2026-12-03 15:41:40 UTC  CROP  P10 P10_c01.jpg scan_box=18,748,263,817 size=700x197
2026-12-03 15:41:41 UTC  CROP  P12 P12_c01.jpg scan_box=217,856,427,957 size=700x337
2026-12-03 15:42:41 UTC  READINGS  places=6 letters=6 seen_sha256=01e5ffe8359c55fba844aff42c774a20177f8c990dc88ca6b66dba87020d0a51
2026-12-03 15:43:48 UTC  CROP  P09 P09_c02.jpg scan_box=204,651,307,863 size=340x700
2026-12-03 15:43:49 UTC  CROP  X01 X01_c01.jpg scan_box=17,751,204,812 size=700x228 on=G02
2026-12-03 15:45:36 UTC  APPLY  places=6 changed=6 page_sha256=4ea003bb1bf6f92dad40c231b9c312012149d2864676418f5820a230488ef627 answers_sha256=134086f15b9c199994cd001abc3c9c1a342244f104834a5aa8fc4ce65a4ed116 unknown_commands=0
2026-12-03 15:45:37 UTC  DONE  all conditions hold
2026-12-03 15:46:16 UTC  DONE  all conditions hold
```
