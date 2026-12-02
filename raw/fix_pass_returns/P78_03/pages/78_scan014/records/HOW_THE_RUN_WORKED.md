# How the run worked: P78_03_78_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_03_78_014

Page: cote 78, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 08:30:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:44:41 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=14
2026-12-02 07:58:18 UTC  CROP  P01 P01_c01.jpg scan_box=997,75,1199,145 size=700x243
2026-12-02 07:58:19 UTC  CROP  P06 P06_c01.jpg scan_box=887,639,1151,734 size=700x252
2026-12-02 07:58:19 UTC  CROP  P06 P06_c02.jpg scan_box=517,726,727,828 size=700x340
2026-12-02 07:58:19 UTC  CROP  P07 P07_c01.jpg scan_box=292,780,379,844 size=700x515
2026-12-02 07:58:19 UTC  CROP  P08 P08_c01.jpg scan_box=784,817,885,891 size=700x513
2026-12-02 07:58:19 UTC  CROP  P09 P09_c01.jpg scan_box=1145,941,1334,1009 size=700x252
2026-12-02 07:58:19 UTC  CROP  P10 P10_c01.jpg scan_box=1341,942,1419,1011 size=700x619
2026-12-02 07:58:19 UTC  CROP  P11 P11_c01.jpg scan_box=1441,934,1640,1015 size=700x285
2026-12-02 07:58:19 UTC  CROP  P12 P12_c01.jpg scan_box=627,1156,956,1230 size=700x157
2026-12-02 07:58:20 UTC  CROP  P12 P12_c02.jpg scan_box=1276,1206,1536,1292 size=700x232
2026-12-02 07:58:20 UTC  CROP  P12 P12_c03.jpg scan_box=1056,1370,1556,1452 size=700x115
2026-12-02 07:58:20 UTC  CROP  P12 P12_c04.jpg scan_box=1438,1366,1671,1478 size=700x336 on=G05
2026-12-02 07:58:20 UTC  CROP  P13 P13_c01.jpg scan_box=1344,1453,1630,1573 size=700x294
2026-12-02 07:58:20 UTC  CROP  P13 P13_c02.jpg scan_box=669,1564,768,1618 size=700x382
2026-12-02 07:58:20 UTC  CROP  P14 P14_c01.jpg scan_box=1008,2155,1159,2237 size=700x380
2026-12-02 08:00:03 UTC  READINGS  places=11 letters=21 seen_sha256=967114a8c28a4995c314a120e0d33ca0b958e3075886e737a6527de0979f761e
2026-12-02 08:02:12 UTC  APPLY  places=11 changed=7 page_sha256=3a7cbcabfb6e844d19e17c90053badae1d84cf49a8da9747bb8f6b8e7a099d0c answers_sha256=03f3023a533ce2b93ac421bbec423c99b98f4a7b904097c0e566128c8cda192f unknown_commands=0
2026-12-02 08:02:13 UTC  DONE  all conditions hold
2026-12-02 08:19:51 UTC  APPLY  places=11 changed=7 page_sha256=3a7cbcabfb6e844d19e17c90053badae1d84cf49a8da9747bb8f6b8e7a099d0c answers_sha256=03f3023a533ce2b93ac421bbec423c99b98f4a7b904097c0e566128c8cda192f unknown_commands=0
2026-12-02 08:19:51 UTC  DONE  all conditions hold
2026-12-02 08:30:13 UTC  DONE  all conditions hold
```
