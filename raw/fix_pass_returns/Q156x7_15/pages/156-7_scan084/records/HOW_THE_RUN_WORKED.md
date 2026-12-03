# How the run worked: Q156x7_15_156-7_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_15_156-7_084

Page: cote 156-7, scan 84. Written by tools/done.py from out/progress.log, 2026-12-03 12:30:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| HIS | 2 |
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:17:34 UTC  PLACES  places=18 pictures=5 his=2 placed_by_map=21
2026-12-03 12:19:02 UTC  CROP  P02 P02_c01.jpg scan_box=1058,325,1434,402 size=700x143
2026-12-03 12:19:02 UTC  CROP  P04 P04_c01.jpg scan_box=981,529,1244,612 size=700x221
2026-12-03 12:19:02 UTC  CROP  P05 P05_c01.jpg scan_box=317,659,498,737 size=700x302
2026-12-03 12:19:02 UTC  CROP  P06 P06_c01.jpg scan_box=756,731,863,811 size=700x523
2026-12-03 12:19:03 UTC  CROP  P07 P07_c01.jpg scan_box=664,829,726,921 size=472x700
2026-12-03 12:19:03 UTC  CROP  P09 P09_c01.jpg scan_box=1325,804,1624,938 size=700x314
2026-12-03 12:19:03 UTC  CROP  P10 P10_c01.jpg scan_box=891,1017,1193,1096 size=700x183
2026-12-03 12:19:03 UTC  CROP  P10 P10_c02.jpg scan_box=857,1126,1155,1253 size=700x298
2026-12-03 12:19:03 UTC  CROP  P11 P11_c01.jpg scan_box=329,1465,448,1568 size=700x606
2026-12-03 12:19:03 UTC  CROP  P12 P12_c01.jpg scan_box=750,1803,1205,1881 size=700x120
2026-12-03 12:19:04 UTC  CROP  P13 P13_c01.jpg scan_box=303,1894,432,1946 size=700x282
2026-12-03 12:19:04 UTC  CROP  P14 P14_c01.jpg scan_box=487,1842,674,1925 size=700x311
2026-12-03 12:19:04 UTC  CROP  P16 P16_c01.jpg scan_box=298,2034,889,2172 size=700x163 on=G04
2026-12-03 12:19:04 UTC  CROP  P17 P17_c01.jpg scan_box=1245,2226,1648,2289 size=700x109
2026-12-03 12:19:04 UTC  CROP  P18 P18_c01.jpg scan_box=950,2246,1508,2313 size=700x84
2026-12-03 12:19:04 UTC  CROP  P19 P19_c01.jpg scan_box=332,2304,600,2349 size=700x118
2026-12-03 12:19:04 UTC  CROP  P20 P20_c01.jpg scan_box=595,2303,855,2349 size=700x124
2026-12-03 12:19:05 UTC  CROP  P21 P21_c01.jpg scan_box=1246,2287,1528,2346 size=700x146
2026-12-03 12:21:11 UTC  CROP  P14 P14_c02.jpg scan_box=301,1878,778,1973 size=700x139 on=G04
2026-12-03 12:21:11 UTC  CROP  P17 P17_c02.jpg scan_box=1378,2161,1649,2237 size=700x196
2026-12-03 12:21:11 UTC  CROP  P19 P19_c02.jpg scan_box=324,2309,624,2348 size=700x91
2026-12-03 12:21:11 UTC  CROP  X01 X01_c01.jpg scan_box=930,413,1173,507 size=700x271 on=G01
2026-12-03 12:22:17 UTC  READINGS  places=18 letters=36 seen_sha256=c0e6bfd71f992ebd860f47d8811a09db310ab9f00b9f0a21403f798af900c870
2026-12-03 12:26:38 UTC  APPLY  places=18 changed=8 page_sha256=1ec19c21a5a84fe1ad9fd5dd88b7d98bc833beac876a7b0b6331e172a9849bc6 answers_sha256=1ff7cd3484ed571256bc9209c362e3558f29c16eb908cd77cd918aec51756fbc unknown_commands=0
2026-12-03 12:26:38 UTC  DONE  all conditions hold
2026-12-03 12:28:03 UTC  DONE  all conditions hold
2026-12-03 12:30:57 UTC  DONE  all conditions hold
```
