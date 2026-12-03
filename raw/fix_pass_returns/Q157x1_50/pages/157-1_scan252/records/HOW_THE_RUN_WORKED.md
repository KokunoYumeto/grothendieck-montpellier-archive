# How the run worked: Q157x1_50_157-1_252

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_50_157-1_252

Page: cote 157-1, scan 252. Written by tools/done.py from out/progress.log, 2026-12-03 15:51:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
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
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:28 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=15
2026-12-03 15:46:24 UTC  CROP  P01 P01_c01.jpg scan_box=764,240,865,301 size=700x423
2026-12-03 15:46:24 UTC  CROP  P01 P01_c02.jpg scan_box=868,193,1068,287 size=700x329
2026-12-03 15:46:25 UTC  CROP  P03 P03_c01.jpg scan_box=828,349,892,465 size=386x700
2026-12-03 15:46:25 UTC  CROP  P04 P04_c01.jpg scan_box=419,478,610,559 size=700x297
2026-12-03 15:46:25 UTC  CROP  P05 P05_c01.jpg scan_box=756,638,830,712 size=700x700
2026-12-03 15:46:25 UTC  CROP  P07 P07_c01.jpg scan_box=614,1100,836,1196 size=700x303
2026-12-03 15:46:26 UTC  CROP  P08 P08_c01.jpg scan_box=1028,1268,1566,1359 size=700x118
2026-12-03 15:46:26 UTC  CROP  P11 P11_c01.jpg scan_box=333,1675,684,1758 size=700x166
2026-12-03 15:46:26 UTC  CROP  P12 P12_c01.jpg scan_box=509,1755,659,1853 size=700x457
2026-12-03 15:46:27 UTC  CROP  P12 P12_c02.jpg scan_box=705,1747,850,1838 size=700x439
2026-12-03 15:46:27 UTC  CROP  P12 P12_c03.jpg scan_box=927,1729,1033,1800 size=700x469
2026-12-03 15:46:27 UTC  CROP  P13 P13_c01.jpg scan_box=1397,1796,1573,1895 size=700x394
2026-12-03 15:46:28 UTC  CROP  X01 X01_c01.jpg scan_box=560,2068,700,2180 size=700x560 on=G04
2026-12-03 15:47:47 UTC  READINGS  places=9 letters=9 seen_sha256=abde2fec71060b700e22f06363bec56c190dee16c2045d6ec759411805a460c3
2026-12-03 15:49:01 UTC  CROP  P07 P07_c02.jpg scan_box=609,1127,809,1234 size=700x374
2026-12-03 15:49:01 UTC  CROP  X02 X02_c01.jpg scan_box=571,1401,710,1497 size=700x483 on=G02
2026-12-03 15:51:20 UTC  APPLY  places=9 changed=9 page_sha256=3de01f261623c3f3ae09b959cb90d87b714903e63deaff1d31275fa4446029ea answers_sha256=ea71038ac4e158656e5faebaa0e74c885066197460a2c4cc67ac3c18c8decffc unknown_commands=0
2026-12-03 15:51:20 UTC  DONE  all conditions hold
```
