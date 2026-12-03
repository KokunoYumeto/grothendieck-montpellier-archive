# How the run worked: Q157x2_17_157-2_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_17_157-2_083

Page: cote 157-2, scan 83. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:07 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=22
2026-12-03 15:35:07 UTC  CROP  P01 P01_c01.jpg scan_box=417,98,546,153 size=700x298
2026-12-03 15:35:07 UTC  CROP  P05 P05_c01.jpg scan_box=428,596,491,651 size=700x611
2026-12-03 15:35:07 UTC  CROP  P10 P10_c01.jpg scan_box=404,1175,600,1281 size=700x379
2026-12-03 15:35:08 UTC  CROP  P11 P11_c01.jpg scan_box=279,1308,593,1394 size=700x192
2026-12-03 15:35:08 UTC  CROP  P12 P12_c01.jpg scan_box=952,1234,1107,1299 size=700x294
2026-12-03 15:35:08 UTC  CROP  P13 P13_c01.jpg scan_box=886,1329,1037,1414 size=700x394
2026-12-03 15:35:08 UTC  CROP  P14 P14_c01.jpg scan_box=1299,1594,1407,1683 size=700x577
2026-12-03 15:35:08 UTC  CROP  P18 P18_c01.jpg scan_box=1155,1815,1330,1903 size=700x352
2026-12-03 15:35:09 UTC  CROP  P19 P19_c01.jpg scan_box=682,1966,1202,2100 size=700x180
2026-12-03 15:35:09 UTC  CROP  P20 P20_c01.jpg scan_box=617,2107,764,2164 size=700x271
2026-12-03 15:35:09 UTC  CROP  P21 P21_c01.jpg scan_box=734,2155,1160,2276 size=700x199
2026-12-03 15:35:09 UTC  CROP  P22 P22_c01.jpg scan_box=1063,2190,1671,2308 size=700x136
2026-12-03 15:36:07 UTC  READINGS  places=12 letters=12 seen_sha256=9e7091cef6180e43886856c7034f3e6a2633d33b4bbe5c6ce1790fa6a9354f40
2026-12-03 15:37:06 UTC  CROP  P13 P13_c02.jpg scan_box=1564,1266,1664,1357 size=700x637
2026-12-03 15:38:40 UTC  APPLY  places=12 changed=8 page_sha256=97b7bd84bc809983779af44f264ca67b3f8920da6857e95455727253a8ac30c3 answers_sha256=57a204ed72a64df47aed31b91366016bf72f6019b6d7bf905657791656c43eba unknown_commands=0
2026-12-03 15:38:40 UTC  DONE  all conditions hold
2026-12-03 16:01:24 UTC  DONE  all conditions hold
```
