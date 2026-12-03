# How the run worked: Q157x3_30_157-3_151

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_30_157-3_151

Page: cote 157-3, scan 151. Written by tools/done.py from out/progress.log, 2026-12-03 16:15:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 2 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:03:55 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=15
2026-12-03 16:05:32 UTC  CROP  P02 P02_c01.jpg scan_box=256,281,538,375 size=700x233
2026-12-03 16:05:32 UTC  CROP  P03 P03_c01.jpg scan_box=748,261,927,342 size=700x317
2026-12-03 16:05:32 UTC  CROP  P04 P04_c01.jpg scan_box=265,583,371,706 size=603x700
2026-12-03 16:05:32 UTC  CROP  P05 P05_c01.jpg scan_box=700,647,1191,813 size=700x237
2026-12-03 16:05:32 UTC  CROP  P10 P10_c01.jpg scan_box=604,1320,932,1449 size=700x275
2026-12-03 16:05:33 UTC  CROP  P14 P14_c01.jpg scan_box=270,1709,662,1851 size=700x254
2026-12-03 16:05:33 UTC  CROP  P15 P15_c01.jpg scan_box=1230,2089,1674,2205 size=700x183
2026-12-03 16:05:33 UTC  CROP  P16 P16_c01.jpg scan_box=15,408,616,961 size=700x644 on=G02
2026-12-03 16:05:33 UTC  CROP  P17 P17_c01.jpg scan_box=371,1129,1016,1690 size=700x609 on=G03
2026-12-03 16:05:34 UTC  CROP  P17 P17_c02.jpg scan_box=24,1558,563,2042 size=700x629 on=G03
2026-12-03 16:05:34 UTC  CROP  P17 P17_c03.jpg scan_box=18,1970,375,2279 size=700x606 on=G03
2026-12-03 16:07:41 UTC  READINGS  places=9 letters=9 seen_sha256=c6af56f48fc82bc4403f3edeb5725b9ba43277cbc97a98129caa7f79dd004270
2026-12-03 16:09:51 UTC  CROP  X01 X01_c01.jpg scan_box=693,377,795,440 size=700x432 on=G01
2026-12-03 16:09:51 UTC  CROP-REFUSED  P10 used=12 cap=11
2026-12-03 16:09:51 UTC  CROP-REFUSED  P05 used=12 cap=11
2026-12-03 16:14:55 UTC  APPLY  places=9 changed=10 page_sha256=3a4f13c57d31ad74d091af0bb55388c049e51f7f17e37b1ad0c636697aa478c5 answers_sha256=363be0f0b370e8710afbd2e68055902036567b0924fb7e2ce2bbfa1cfdf02f1a unknown_commands=0
2026-12-03 16:14:55 UTC  DONE  all conditions hold
2026-12-03 16:15:34 UTC  DONE  all conditions hold
```
