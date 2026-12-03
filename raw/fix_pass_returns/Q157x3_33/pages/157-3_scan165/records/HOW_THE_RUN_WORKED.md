# How the run worked: Q157x3_33_157-3_165

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_33_157-3_165

Page: cote 157-3, scan 165. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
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
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:29 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=16
2026-12-03 15:36:19 UTC  CROP  P03 P03_c01.jpg scan_box=121,541,646,667 size=700x168
2026-12-03 15:36:19 UTC  CROP  P04 P04_c01.jpg scan_box=1397,658,1645,754 size=700x271
2026-12-03 15:36:19 UTC  CROP  P05 P05_c01.jpg scan_box=1217,1327,1439,1421 size=700x296
2026-12-03 15:36:19 UTC  CROP  P07 P07_c01.jpg scan_box=1199,1438,1477,1522 size=700x212
2026-12-03 15:36:20 UTC  CROP  P09 P09_c01.jpg scan_box=744,1647,921,1777 size=700x514
2026-12-03 15:36:20 UTC  CROP  P09 P09_c02.jpg scan_box=954,1647,1420,1741 size=700x141
2026-12-03 15:36:20 UTC  CROP  P09 P09_c03.jpg scan_box=1413,1602,1673,1708 size=700x285
2026-12-03 15:36:20 UTC  CROP  P10 P10_c01.jpg scan_box=210,1765,743,1874 size=700x143
2026-12-03 15:36:21 UTC  CROP  P11 P11_c01.jpg scan_box=767,1731,905,1831 size=700x507
2026-12-03 15:36:21 UTC  CROP  P13 P13_c01.jpg scan_box=79,1932,325,2054 size=700x347
2026-12-03 15:36:21 UTC  CROP  P16 P16_c01.jpg scan_box=810,2069,1248,2197 size=700x205
2026-12-03 15:38:06 UTC  READINGS  places=9 letters=9 seen_sha256=3e677846fca60d85f2e5c343393ca5a6fe290b7cb4b1845d3473720133797e82
2026-12-03 15:40:24 UTC  CROP  X01 X01_c01.jpg scan_box=927,1975,1515,2085 size=700x131 on=G03
2026-12-03 15:41:47 UTC  APPLY  places=9 changed=8 page_sha256=19b5e7fc4ea5d56b4a334373de2e6c3788116d5eafd62aa68033ff2e2b7fd8fd answers_sha256=e4dfbfa15bef0799052412fd27367c3eaf45e18c33d270979372fd6739de0071 unknown_commands=0
2026-12-03 15:41:47 UTC  DONE  all conditions hold
2026-12-03 15:47:29 UTC  DONE  all conditions hold
```
