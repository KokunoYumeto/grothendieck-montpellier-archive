# How the run worked: Q157x2_18_157-2_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_18_157-2_088

Page: cote 157-2, scan 88. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:38:57 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=21
2026-12-03 20:39:14 UTC  CROP  P01 P01_c01.jpg scan_box=620,409,766,486 size=700x369
2026-12-03 20:39:14 UTC  CROP  P02 P02_c01.jpg scan_box=761,499,1021,593 size=700x253
2026-12-03 20:39:15 UTC  CROP  P04 P04_c01.jpg scan_box=697,601,1025,708 size=700x228
2026-12-03 20:39:15 UTC  CROP  P05 P05_c01.jpg scan_box=650,673,790,838 size=594x700
2026-12-03 20:39:15 UTC  CROP  P06 P06_c01.jpg scan_box=252,819,389,924 size=700x536
2026-12-03 20:39:15 UTC  CROP  P08 P08_c01.jpg scan_box=699,812,917,907 size=700x305
2026-12-03 20:39:15 UTC  CROP  P10 P10_c01.jpg scan_box=692,1096,881,1203 size=700x396
2026-12-03 20:39:15 UTC  CROP  P13 P13_c01.jpg scan_box=399,1333,663,1435 size=700x270
2026-12-03 20:39:15 UTC  CROP  P14 P14_c01.jpg scan_box=1028,1380,1236,1484 size=700x350
2026-12-03 20:39:15 UTC  CROP  P16 P16_c01.jpg scan_box=1069,1581,1451,1686 size=700x192
2026-12-03 20:39:15 UTC  CROP  P17 P17_c01.jpg scan_box=1439,1576,1622,1666 size=700x344
2026-12-03 20:39:15 UTC  CROP  P19 P19_c01.jpg scan_box=445,1833,674,1951 size=700x361
2026-12-03 20:39:35 UTC  READINGS  places=12 letters=12 seen_sha256=1870c59c9b1e30b65db9ccefb11bf9087547e5838f6023eb57d9e91aad76e443
2026-12-03 20:39:41 UTC  CROP  P01 P01_c02.jpg scan_box=239,103,953,395 size=700x286 on=page.jpg
2026-12-03 20:39:41 UTC  CROP  P01 P01_c03.jpg scan_box=917,99,1615,399 size=700x301 on=page.jpg
2026-12-03 20:40:15 UTC  APPLY  places=12 changed=10 page_sha256=07fe254431a553d3ca26ca902c4210f8436c135fba682d374ea54c28b3713d35 answers_sha256=d27d3282bfd5f1cf30172a0297726602b290319951622737d9e80bdf64fefabb unknown_commands=0
2026-12-03 20:40:15 UTC  DONE  all conditions hold
2026-12-03 20:45:38 UTC  DONE  all conditions hold
```
