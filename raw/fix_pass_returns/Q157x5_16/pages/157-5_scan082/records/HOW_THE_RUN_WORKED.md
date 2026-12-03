# How the run worked: Q157x5_16_157-5_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_16_157-5_082

Page: cote 157-5, scan 82. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:17 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=15
2026-12-03 15:54:16 UTC  CROP  P01 P01_c01.jpg scan_box=371,105,553,195 size=700x346
2026-12-03 15:54:16 UTC  CROP  P02 P02_c01.jpg scan_box=1357,94,1634,194 size=700x253
2026-12-03 15:54:16 UTC  CROP  P03 P03_c01.jpg scan_box=210,403,594,528 size=700x228
2026-12-03 15:54:16 UTC  CROP  P05 P05_c01.jpg scan_box=1065,419,1136,465 size=700x454
2026-12-03 15:54:17 UTC  CROP  P07 P07_c01.jpg scan_box=1084,838,1213,909 size=700x385
2026-12-03 15:54:17 UTC  CROP  P08 P08_c01.jpg scan_box=889,936,1095,1029 size=700x316
2026-12-03 15:54:17 UTC  CROP  P09 P09_c01.jpg scan_box=250,1586,491,1687 size=700x293
2026-12-03 15:54:17 UTC  CROP  P10 P10_c01.jpg scan_box=524,1572,663,1640 size=700x342
2026-12-03 15:54:17 UTC  CROP  P11 P11_c01.jpg scan_box=1114,1534,1244,1580 size=700x248
2026-12-03 15:55:05 UTC  READINGS  places=9 letters=9 seen_sha256=2db8232c617bb38d1ba678d6cb07baffe5e56aaca0d776af1e30231a4b71c3b8
2026-12-03 15:55:50 UTC  CROP  X01 X01_c01.jpg scan_box=939,868,1018,911 size=700x381 on=G03
2026-12-03 15:55:50 UTC  CROP  X02 X02_c01.jpg scan_box=973,1836,1059,1898 size=700x505 on=G04
2026-12-03 15:57:20 UTC  APPLY  places=9 changed=8 page_sha256=5dc54bd518acea01841948c40684f59cf7641d61dc525d974f0f9c6d7dee2ab4 answers_sha256=fb87ce2200dc64a1ccc9821ede9eab75ff63c3cb2b96bec8e40b7b7817ba6cc5 unknown_commands=0
2026-12-03 15:57:20 UTC  DONE  all conditions hold
```
