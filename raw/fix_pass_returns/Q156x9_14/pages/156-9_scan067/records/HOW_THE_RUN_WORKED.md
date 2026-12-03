# How the run worked: Q156x9_14_156-9_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_14_156-9_067

Page: cote 156-9, scan 67. Written by tools/done.py from out/progress.log, 2026-12-03 15:16:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:10:49 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=17
2026-12-03 15:11:41 UTC  CROP  P01 P01_c01.jpg scan_box=558,143,662,199 size=700x377
2026-12-03 15:11:42 UTC  CROP  P01 P01_c02.jpg scan_box=926,141,1052,222 size=700x450
2026-12-03 15:11:42 UTC  CROP  P02 P02_c01.jpg scan_box=242,255,415,326 size=700x287
2026-12-03 15:11:43 UTC  CROP  P03 P03_c01.jpg scan_box=793,246,1124,328 size=700x173
2026-12-03 15:11:44 UTC  CROP  P04 P04_c01.jpg scan_box=1327,351,1566,447 size=700x281
2026-12-03 15:11:45 UTC  CROP  P05 P05_c01.jpg scan_box=534,651,744,787 size=700x453
2026-12-03 15:11:45 UTC  CROP  P07 P07_c01.jpg scan_box=1327,816,1655,933 size=700x250
2026-12-03 15:11:46 UTC  CROP  P08 P08_c01.jpg scan_box=407,908,612,997 size=700x304
2026-12-03 15:11:46 UTC  CROP  P09 P09_c01.jpg scan_box=413,976,577,1085 size=700x465
2026-12-03 15:11:47 UTC  CROP  P10 P10_c01.jpg scan_box=553,1101,1042,1209 size=700x155
2026-12-03 15:11:47 UTC  CROP  P12 P12_c01.jpg scan_box=304,1486,564,1600 size=700x307
2026-12-03 15:11:48 UTC  CROP  P14 P14_c01.jpg scan_box=729,1865,946,1931 size=700x213
2026-12-03 15:11:49 UTC  CROP  P14 P14_c02.jpg scan_box=1080,1864,1287,1943 size=700x267
2026-12-03 15:11:49 UTC  CROP  P15 P15_c01.jpg scan_box=326,1966,543,2039 size=700x235
2026-12-03 15:11:50 UTC  CROP  P16 P16_c01.jpg scan_box=671,2037,842,2105 size=700x278
2026-12-03 15:11:50 UTC  CROP  P17 P17_c01.jpg scan_box=748,2265,893,2345 size=700x386
2026-12-03 15:12:42 UTC  CROP  P05 P05_c02.jpg scan_box=743,679,1028,770 size=700x224
2026-12-03 15:13:29 UTC  READINGS  places=14 letters=27 seen_sha256=cdba7770e2ca56ed2d12123f7ea127206feab0c425001b56ee0eb1aa72e8555c
2026-12-03 15:16:11 UTC  APPLY  places=14 changed=8 page_sha256=09cc11e0b4060b15106c217c1ec68e3f33d152e747da30d5d19ffcf2492c3b85 answers_sha256=f688bd2fad4b75c8727263f10b5de56712ed66ea225f01ed5a9755600d732d0f unknown_commands=0
2026-12-03 15:16:11 UTC  DONE  all conditions hold
```
