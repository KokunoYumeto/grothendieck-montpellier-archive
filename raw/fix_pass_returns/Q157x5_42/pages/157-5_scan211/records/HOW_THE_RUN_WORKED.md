# How the run worked: Q157x5_42_157-5_211

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_42_157-5_211

Page: cote 157-5, scan 211. Written by tools/done.py from out/progress.log, 2026-12-03 18:18:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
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
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:13:39 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=17
2026-12-03 18:14:27 UTC  CROP  P01 P01_c01.jpg scan_box=1299,64,1471,145 size=700x330
2026-12-03 18:14:27 UTC  CROP  P03 P03_c01.jpg scan_box=613,504,747,614 size=700x575
2026-12-03 18:14:27 UTC  CROP  P04 P04_c01.jpg scan_box=492,705,758,788 size=700x218
2026-12-03 18:14:28 UTC  CROP  P07 P07_c01.jpg scan_box=489,1617,782,1724 size=700x256
2026-12-03 18:14:28 UTC  CROP  P11 P11_c01.jpg scan_box=1533,1715,1672,1807 size=700x463
2026-12-03 18:14:28 UTC  CROP  P13 P13_c01.jpg scan_box=974,1964,1219,2052 size=700x251
2026-12-03 18:14:28 UTC  CROP  P14 P14_c01.jpg scan_box=275,2188,373,2278 size=700x643
2026-12-03 18:14:28 UTC  CROP  P18 P18_c01.jpg scan_box=31,317,359,621 size=700x649
2026-12-03 18:14:28 UTC  CROP  P19 P19_c01.jpg scan_box=36,637,472,954 size=700x509
2026-12-03 18:14:29 UTC  CROP  P19 P19_c02.jpg scan_box=195,674,622,1005 size=700x543
2026-12-03 18:15:33 UTC  READINGS  places=9 letters=9 seen_sha256=5e2adcb1dfb7d892b5a88160b18c5f41ecf766696d608b49725e6e8065345ae7
2026-12-03 18:16:48 UTC  CROP  P11 P11_c02.jpg scan_box=1140,1748,1541,1836 size=700x154
2026-12-03 18:18:29 UTC  APPLY  places=9 changed=8 page_sha256=83d6411aea7b26cbf7a3ede100e265e124ae33a2c74b0f5c6ca14799f2e9c3ea answers_sha256=f5fd39afc3b525036b979ed3056d70becf7f233c07244a6f4977dfec6a28ce9d unknown_commands=0
2026-12-03 18:18:29 UTC  DONE  all conditions hold
```
