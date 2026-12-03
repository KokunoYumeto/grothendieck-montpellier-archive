# How the run worked: Q157x3_12_157-3_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_12_157-3_057

Page: cote 157-3, scan 57. Written by tools/done.py from out/progress.log, 2026-12-03 15:39:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:53 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=36
2026-12-03 15:35:32 UTC  CROP  P02 P02_c01.jpg scan_box=1113,100,1245,159 size=700x313
2026-12-03 15:35:33 UTC  CROP  P08 P08_c01.jpg scan_box=220,576,383,636 size=700x258
2026-12-03 15:35:33 UTC  CROP  P10 P10_c01.jpg scan_box=1316,553,1413,604 size=700x368
2026-12-03 15:35:33 UTC  CROP  P15 P15_c01.jpg scan_box=693,780,757,870 size=498x700
2026-12-03 15:35:33 UTC  CROP  P16 P16_c01.jpg scan_box=1530,758,1655,809 size=700x286
2026-12-03 15:35:33 UTC  CROP  P18 P18_c01.jpg scan_box=495,1012,610,1089 size=700x469
2026-12-03 15:35:34 UTC  CROP  P21 P21_c01.jpg scan_box=796,1158,971,1250 size=700x368
2026-12-03 15:35:34 UTC  CROP  P24 P24_c01.jpg scan_box=349,1353,427,1417 size=700x574
2026-12-03 15:35:34 UTC  CROP  P36 P36_c01.jpg scan_box=985,2219,1089,2276 size=700x384
2026-12-03 15:36:07 UTC  CROP  P29 P29_c01.jpg scan_box=946,1656,1044,1726 size=700x500
2026-12-03 15:36:41 UTC  READINGS  places=9 letters=9 seen_sha256=1b97e3c138af0634efa78d1a175188df42ba006ca25a4dea156aafac4d623ed8
2026-12-03 15:38:10 UTC  CROP  P35 P35_c01.jpg scan_box=591,2240,780,2297 size=700x211
2026-12-03 15:38:25 UTC  CROP  X01 X01_c01.jpg scan_box=1283,1371,1365,1428 size=700x487 on=G03
2026-12-03 15:39:41 UTC  APPLY  places=9 changed=6 page_sha256=0bfb10fcf96274d916908ff30bbb56f76ae2219d96b639e1d93008d448e85083 answers_sha256=e32aaab9673decaa6d608eff17c3204a084fa27d16b2a10a61305f4ffdfe134d unknown_commands=0
2026-12-03 15:39:41 UTC  DONE  all conditions hold
```
