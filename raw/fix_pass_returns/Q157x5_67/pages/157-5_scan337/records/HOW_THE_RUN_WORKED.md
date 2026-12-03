# How the run worked: Q157x5_67_157-5_337

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_67_157-5_337

Page: cote 157-5, scan 337. Written by tools/done.py from out/progress.log, 2026-12-03 16:31:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:16:54 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=17
2026-12-03 16:17:34 UTC  CROP  P01 P01_c01.jpg scan_box=993,106,1377,194 size=700x160
2026-12-03 16:17:34 UTC  CROP  P06 P06_c01.jpg scan_box=985,708,1151,782 size=700x312
2026-12-03 16:17:34 UTC  CROP  P07 P07_c01.jpg scan_box=831,841,1016,899 size=700x219
2026-12-03 16:17:35 UTC  CROP  P09 P09_c01.jpg scan_box=1086,1408,1439,1498 size=700x178
2026-12-03 16:17:35 UTC  CROP  P10 P10_c01.jpg scan_box=884,1500,997,1580 size=700x496
2026-12-03 16:17:35 UTC  CROP  P11 P11_c01.jpg scan_box=493,1636,659,1727 size=700x384
2026-12-03 16:17:35 UTC  CROP  P12 P12_c01.jpg scan_box=755,1627,900,1712 size=700x410
2026-12-03 16:17:35 UTC  CROP  P13 P13_c01.jpg scan_box=602,1837,857,1954 size=700x321
2026-12-03 16:17:36 UTC  CROP  P13 P13_c02.jpg scan_box=855,1825,1195,1922 size=700x200
2026-12-03 16:17:36 UTC  CROP  P14 P14_c01.jpg scan_box=268,1952,439,2060 size=700x442
2026-12-03 16:17:36 UTC  CROP  P16 P16_c01.jpg scan_box=291,2137,668,2262 size=700x232
2026-12-03 16:17:36 UTC  CROP  P17 P17_c01.jpg scan_box=1303,2109,1645,2202 size=700x190
2026-12-03 16:18:55 UTC  READINGS  places=11 letters=11 seen_sha256=6eeb57bb6397d2e89d40207ca3b1c0155685f852f1d8fec937ef2b6b8c43b389
2026-12-03 16:20:18 UTC  CROP  X01 X01_c01.jpg scan_box=538,1156,889,1300 size=700x287 on=page.jpg
2026-12-03 16:20:18 UTC  CROP  X01 X01_c02.jpg scan_box=833,1156,1379,1424 size=700x344 on=page.jpg
2026-12-03 16:21:07 UTC  APPLY  places=11 changed=10 page_sha256=79460b05134ee1d37ceaab347c1d2453bcab0242aad5f11d9879b17f50dcc014 answers_sha256=5c27e605d5674c7a51364296a54c0c000fc3292913921b6773677885d730b2cd unknown_commands=0
2026-12-03 16:21:07 UTC  DONE  all conditions hold
2026-12-03 16:31:08 UTC  DONE  all conditions hold
```
