# How the run worked: Q157x2_19_157-2_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_19_157-2_093

Page: cote 157-2, scan 93. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:53 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=24
2026-12-03 15:52:53 UTC  CROP  P01 P01_c01.jpg scan_box=276,128,439,207 size=700x339
2026-12-03 15:52:53 UTC  CROP  P04 P04_c01.jpg scan_box=1096,285,1275,402 size=700x458
2026-12-03 15:52:53 UTC  CROP  P04 P04_c02.jpg scan_box=981,543,1072,650 size=595x700
2026-12-03 15:52:53 UTC  CROP  P06 P06_c01.jpg scan_box=1479,846,1618,938 size=700x463
2026-12-03 15:52:54 UTC  CROP  P07 P07_c01.jpg scan_box=685,1047,1166,1168 size=700x176
2026-12-03 15:52:54 UTC  CROP  P08 P08_c01.jpg scan_box=233,1233,559,1314 size=700x174
2026-12-03 15:52:54 UTC  CROP  P09 P09_c01.jpg scan_box=234,1400,522,1490 size=700x219
2026-12-03 15:52:54 UTC  CROP  P12 P12_c01.jpg scan_box=1440,1661,1560,1755 size=700x548
2026-12-03 15:52:55 UTC  CROP  P16 P16_c01.jpg scan_box=867,1759,1270,1845 size=700x149
2026-12-03 15:52:55 UTC  CROP  P22 P22_c01.jpg scan_box=940,1987,1191,2091 size=700x290
2026-12-03 15:52:55 UTC  CROP  P24 P24_c01.jpg scan_box=633,2232,1037,2336 size=700x180
2026-12-03 15:54:46 UTC  READINGS  places=10 letters=10 seen_sha256=81422d963031e273870249bdabf821bbd6aa817317a04498fa1b499d94a890bb
2026-12-03 15:56:10 UTC  CROP  P04 P04_c03.jpg scan_box=1294,485,1374,578 size=602x700
2026-12-03 15:57:29 UTC  APPLY  places=10 changed=7 page_sha256=441c074414694618e12ad0a1d5f215b16413a1227694ff83a64cc0a955ecaec8 answers_sha256=cfc6462a914e8ad622e747d80a0b84cfcf7f5271891f2bdc5950cfb5eff92cef unknown_commands=0
2026-12-03 15:57:29 UTC  DONE  all conditions hold
```
