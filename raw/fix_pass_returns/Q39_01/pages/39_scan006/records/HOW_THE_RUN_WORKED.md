# How the run worked: Q39_01_39_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q39_01_39_006

Page: cote 39, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: P06 (none (G02 x1.00)).

## The log

```
2026-12-02 09:07:59 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=25
2026-12-02 09:09:36 UTC  CROP  P05 P05_c01.jpg scan_box=486,250,929,379 size=700x204
2026-12-02 09:09:36 UTC  CROP  P05 P05_c02.jpg scan_box=893,248,1276,415 size=700x305
2026-12-02 09:09:36 UTC  CROP  P07 P07_c01.jpg scan_box=1151,490,1554,601 size=700x193
2026-12-02 09:09:36 UTC  CROP  P08 P08_c01.jpg scan_box=494,573,569,637 size=700x597
2026-12-02 09:09:36 UTC  CROP  P09 P09_c01.jpg scan_box=607,657,781,737 size=700x322
2026-12-02 09:09:36 UTC  CROP  P10 P10_c01.jpg scan_box=1269,630,1643,745 size=700x215
2026-12-02 09:09:37 UTC  CROP  P12 P12_c01.jpg scan_box=502,714,742,808 size=700x274
2026-12-02 09:09:37 UTC  CROP  P13 P13_c01.jpg scan_box=1045,735,1130,795 size=700x494
2026-12-02 09:09:37 UTC  CROP  P14 P14_c01.jpg scan_box=1100,806,1195,898 size=700x678
2026-12-02 09:09:37 UTC  CROP  P15 P15_c01.jpg scan_box=615,958,1244,1061 size=700x115
2026-12-02 09:09:37 UTC  CROP  P17 P17_c01.jpg scan_box=606,1195,1140,1312 size=700x153
2026-12-02 09:09:37 UTC  CROP  P18 P18_c01.jpg scan_box=274,1329,502,1446 size=700x359
2026-12-02 09:09:37 UTC  CROP  P20 P20_c01.jpg scan_box=966,1370,1397,1496 size=700x205
2026-12-02 09:09:38 UTC  CROP  P21 P21_c01.jpg scan_box=279,1538,369,1613 size=700x583
2026-12-02 09:09:38 UTC  CROP  P22 P22_c01.jpg scan_box=1001,1480,1175,1574 size=700x378
2026-12-02 09:09:38 UTC  CROP  P23 P23_c01.jpg scan_box=837,1588,1246,1689 size=700x173
2026-12-02 09:09:38 UTC  CROP  P24 P24_c01.jpg scan_box=1040,1665,1293,1748 size=700x230
2026-12-02 09:09:38 UTC  CROP  P25 P25_c01.jpg scan_box=824,1796,913,1876 size=700x629
2026-12-02 09:10:45 UTC  READINGS  places=17 letters=33 seen_sha256=c41d360a1f198d4196bab226ff4030036fa444287442357ace909df9af961e69
2026-12-02 09:11:54 UTC  CROP  P14 P14_c02.jpg scan_box=987,809,1188,900 size=700x317
2026-12-02 09:11:55 UTC  CROP  X02 X02_c01.jpg scan_box=577,1702,774,1805 size=700x366 on=G05
2026-12-02 09:14:09 UTC  APPLY  places=17 changed=12 page_sha256=a1fe8b64abda673385ef395e9a4fb22d86f9278045cd135d4a2b13251da96138 answers_sha256=95e745d12e7e7f34dce79365fd530a7f4d8b646d7fe16741eebdc3480facfa3a unknown_commands=0
2026-12-02 09:14:09 UTC  DONE  all conditions hold
2026-12-02 09:52:25 UTC  DONE  all conditions hold
```
