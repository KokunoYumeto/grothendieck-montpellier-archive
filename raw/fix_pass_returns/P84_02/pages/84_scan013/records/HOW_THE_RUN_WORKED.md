# How the run worked: P84_02_84_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_02_84_013

Page: cote 84, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 08:29:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:13:09 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=16
2026-12-02 08:14:48 UTC  CROP  P01 P01_c01.jpg scan_box=493,152,856,239 size=700x168
2026-12-02 08:14:48 UTC  CROP  P01 P01_c02.jpg scan_box=482,257,783,425 size=700x391
2026-12-02 08:14:48 UTC  CROP  P01 P01_c03.jpg scan_box=795,244,1198,425 size=700x314
2026-12-02 08:14:48 UTC  CROP  P02 P02_c01.jpg scan_box=866,526,1269,665 size=700x241
2026-12-02 08:14:49 UTC  CROP  P04 P04_c01.jpg scan_box=223,943,825,1058 size=700x134
2026-12-02 08:14:49 UTC  CROP  P04 P04_c02.jpg scan_box=838,919,1256,1020 size=700x169
2026-12-02 08:14:49 UTC  CROP  P04 P04_c03.jpg scan_box=1280,906,1677,1047 size=700x249
2026-12-02 08:14:49 UTC  CROP  P06 P06_c01.jpg scan_box=229,1231,375,1309 size=700x374
2026-12-02 08:14:49 UTC  CROP  P07 P07_c01.jpg scan_box=478,1238,844,1371 size=700x254
2026-12-02 08:14:49 UTC  CROP  P08 P08_c01.jpg scan_box=997,1374,1428,1470 size=700x156
2026-12-02 08:14:49 UTC  CROP  P09 P09_c01.jpg scan_box=450,1453,1011,1565 size=700x140
2026-12-02 08:14:50 UTC  CROP  P10 P10_c01.jpg scan_box=753,1638,896,1711 size=700x357
2026-12-02 08:14:50 UTC  CROP  P11 P11_c01.jpg scan_box=626,1777,969,1891 size=700x233
2026-12-02 08:14:50 UTC  CROP  P13 P13_c01.jpg scan_box=664,1869,816,1965 size=700x442
2026-12-02 08:14:50 UTC  CROP  P14 P14_c01.jpg scan_box=608,1955,1133,2059 size=700x139
2026-12-02 08:14:50 UTC  CROP  P15 P15_c01.jpg scan_box=790,2047,1314,2158 size=700x148
2026-12-02 08:14:50 UTC  CROP  P16 P16_c01.jpg scan_box=615,2234,1037,2343 size=700x181
2026-12-02 08:14:50 UTC  CROP  P16 P16_c02.jpg scan_box=1027,2220,1365,2326 size=700x220
2026-12-02 08:14:50 UTC  CROP  P17 P17_c01.jpg scan_box=1160,232,1685,416 size=700x245
2026-12-02 08:16:35 UTC  READINGS  places=14 letters=27 seen_sha256=4068bc82dd39d22e6a4dbf9eb89ab887bce83d0d442e665f0f636b14edf76648
2026-12-02 08:19:41 UTC  APPLY  places=14 changed=8 page_sha256=83cd62f57163a9f74a6db45a84e417d8b3f8325f378410969c637c4f1c7d635d answers_sha256=c4d4447b8ac86a4fcbf71df18f88b1b604e0a0478ab968640fed957585a452ed unknown_commands=0
2026-12-02 08:19:42 UTC  DONE  all conditions hold
2026-12-02 08:29:05 UTC  DONE  all conditions hold
```
