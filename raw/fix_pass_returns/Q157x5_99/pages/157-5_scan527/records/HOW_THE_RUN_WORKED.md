# How the run worked: Q157x5_99_157-5_527

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_99_157-5_527

Page: cote 157-5, scan 527. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:01 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=16
2026-12-03 15:45:01 UTC  CROP  P03 P03_c01.jpg scan_box=1235,180,1396,283 size=700x448
2026-12-03 15:45:01 UTC  CROP  P04 P04_c01.jpg scan_box=1329,425,1572,527 size=700x294
2026-12-03 15:45:01 UTC  CROP  P05 P05_c01.jpg scan_box=364,728,568,816 size=700x302
2026-12-03 15:45:02 UTC  CROP  P07 P07_c01.jpg scan_box=504,805,721,913 size=700x348
2026-12-03 15:45:02 UTC  CROP  P07 P07_c02.jpg scan_box=1234,728,1634,879 size=700x264
2026-12-03 15:45:02 UTC  CROP  P07 P07_c03.jpg scan_box=1259,847,1641,952 size=700x192
2026-12-03 15:45:02 UTC  CROP  P08 P08_c01.jpg scan_box=630,1118,793,1207 size=700x382
2026-12-03 15:45:03 UTC  CROP  P12 P12_c01.jpg scan_box=285,1500,498,1616 size=700x381
2026-12-03 15:45:03 UTC  CROP  P13 P13_c01.jpg scan_box=918,1732,1118,1857 size=700x438
2026-12-03 15:45:03 UTC  CROP  P14 P14_c01.jpg scan_box=528,1869,641,1954 size=700x527
2026-12-03 15:45:03 UTC  CROP  P17 P17_c01.jpg scan_box=20,2074,277,2323 size=700x678
2026-12-03 15:45:04 UTC  CROP  P17 P17_c02.jpg scan_box=246,1987,468,2196 size=700x659
2026-12-03 15:46:36 UTC  READINGS  places=9 letters=9 seen_sha256=27e109bdab36aa8c4b61834e8ce944e37b3275751dec28146e7b18126e06fe1b
2026-12-03 15:48:20 UTC  CROP  X01 X01_c01.jpg scan_box=932,586,1088,662 size=700x341 on=G02
2026-12-03 15:48:20 UTC  CROP  X02 X02_c01.jpg scan_box=1420,1223,1604,1329 size=700x403 on=G03
2026-12-03 15:48:20 UTC  CROP  X03 X03_c01.jpg scan_box=959,2043,1318,2134 size=700x177 on=G03
2026-12-03 15:50:32 UTC  APPLY  places=9 changed=11 page_sha256=db5f79a9df9861be222a0388fcd7916bb3e7ca7767db4575969abd872af0d96a answers_sha256=fff02b0a41444b98bbf94febc1c6c47decbca3dc499dc0d73116b01f8fad13fd unknown_commands=0
2026-12-03 15:50:32 UTC  DONE  all conditions hold
2026-12-03 16:04:13 UTC  DONE  all conditions hold
```
