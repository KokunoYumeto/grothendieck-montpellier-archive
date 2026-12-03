# How the run worked: Q157x2_57_157-2_287

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_57_157-2_287

Page: cote 157-2, scan 287. Written by tools/done.py from out/progress.log, 2026-12-03 20:46:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:44:03 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=18
2026-12-03 20:44:11 UTC  CROP  P01 P01_c01.jpg scan_box=460,98,571,185 size=700x549
2026-12-03 20:44:12 UTC  CROP  P04 P04_c01.jpg scan_box=1066,166,1272,265 size=700x336
2026-12-03 20:44:12 UTC  CROP  P11 P11_c01.jpg scan_box=695,1434,1056,1537 size=700x200
2026-12-03 20:44:12 UTC  CROP  P11 P11_c02.jpg scan_box=689,1529,1082,1612 size=700x148
2026-12-03 20:44:12 UTC  CROP  P11 P11_c03.jpg scan_box=1227,1367,1516,1520 size=700x371
2026-12-03 20:44:12 UTC  CROP  P11 P11_c04.jpg scan_box=1503,1419,1663,1588 size=663x700
2026-12-03 20:44:12 UTC  CROP  P13 P13_c01.jpg scan_box=1038,1619,1182,1700 size=700x394
2026-12-03 20:44:12 UTC  CROP  P15 P15_c01.jpg scan_box=656,1885,1121,2058 size=700x260
2026-12-03 20:44:12 UTC  CROP  P16 P16_c01.jpg scan_box=1220,1879,1393,1998 size=700x482
2026-12-03 20:44:12 UTC  CROP  P17 P17_c01.jpg scan_box=679,2133,896,2237 size=700x335
2026-12-03 20:44:12 UTC  CROP  P17 P17_c02.jpg scan_box=883,2146,1095,2238 size=700x304
2026-12-03 20:44:12 UTC  CROP  P18 P18_c01.jpg scan_box=685,2236,1081,2340 size=700x184
2026-12-03 20:44:12 UTC  CROP  P18 P18_c02.jpg scan_box=1053,2217,1405,2336 size=700x237
2026-12-03 20:45:38 UTC  READINGS  places=8 letters=8 seen_sha256=6cca771b0f58b9c6648effcbbe6747a5cf1aded6f9bae4f3d00c4324f84fd217
2026-12-03 20:46:20 UTC  APPLY  places=8 changed=7 page_sha256=9eb331f9d256fb349bc29e747a59a9f09fb90ec3230d7dcae5a61f2d89ba5279 answers_sha256=e9523d386840ca398dfc70adc73f2b926cc3350d1aa2abec51d3af27af300002 unknown_commands=0
2026-12-03 20:46:20 UTC  DONE  all conditions hold
2026-12-03 20:46:24 UTC  APPLY  places=8 changed=7 page_sha256=9eb331f9d256fb349bc29e747a59a9f09fb90ec3230d7dcae5a61f2d89ba5279 answers_sha256=90504c5656fa9be5a168a5beebc7e54e4fa1ff876c7a2c71f485e101f0a12435 unknown_commands=0
2026-12-03 20:46:24 UTC  DONE  all conditions hold
2026-12-03 20:46:38 UTC  DONE  all conditions hold
```
