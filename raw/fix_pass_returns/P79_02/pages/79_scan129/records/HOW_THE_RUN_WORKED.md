# How the run worked: P79_02_79_129

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_02_79_129

Page: cote 79, scan 129. Written by tools/done.py from out/progress.log, 2026-12-01 18:42:17 UTC.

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
| a letter | 6 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:38:26 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=14
2026-12-01 18:39:19 UTC  CROP  P01 P01_c01.jpg scan_box=646,23,881,157 size=700x399
2026-12-01 18:39:20 UTC  CROP  P01 P01_c02.jpg scan_box=889,78,1006,299 size=371x700
2026-12-01 18:39:20 UTC  CROP  P01 P01_c03.jpg scan_box=1006,43,1255,305 size=665x700
2026-12-01 18:39:20 UTC  CROP  P02 P02_c01.jpg scan_box=1452,346,1600,442 size=700x454
2026-12-01 18:39:21 UTC  CROP  P04 P04_c01.jpg scan_box=405,856,603,936 size=700x283
2026-12-01 18:39:21 UTC  CROP  P05 P05_c01.jpg scan_box=1189,930,1394,1028 size=700x335
2026-12-01 18:39:22 UTC  CROP  P06 P06_c01.jpg scan_box=1293,1040,1484,1125 size=700x312
2026-12-01 18:39:22 UTC  CROP  P07 P07_c01.jpg scan_box=1592,1042,1661,1145 size=469x700
2026-12-01 18:39:23 UTC  CROP  P08 P08_c01.jpg scan_box=293,1281,632,1394 size=700x233
2026-12-01 18:39:23 UTC  CROP  P12 P12_c01.jpg scan_box=453,1848,742,1946 size=700x237
2026-12-01 18:39:23 UTC  CROP  P13 P13_c01.jpg scan_box=1126,1815,1230,1888 size=700x491
2026-12-01 18:39:24 UTC  CROP  P14 P14_c01.jpg scan_box=550,2049,995,2154 size=700x165
2026-12-01 18:39:24 UTC  CROP  P14 P14_c02.jpg scan_box=1074,1998,1522,2124 size=700x197
2026-12-01 18:40:20 UTC  CROP  P13 P13_c02.jpg scan_box=222,75,349,160 size=700x469 on=G01
2026-12-01 18:40:20 UTC  CROP  P14 P14_c03.jpg scan_box=270,2090,399,2171 size=700x440
2026-12-01 18:40:44 UTC  READINGS  places=11 letters=22 seen_sha256=589e31f69624db19d63c9b1434a46cab06b4aacb25122b69dac640e65f3eb1f8
2026-12-01 18:42:17 UTC  APPLY  places=11 changed=6 page_sha256=b8c6d42471703f353971171d7ff801aa6485d4dbfa5656307323c313f3c13946 answers_sha256=acba5fd5879e2973e789f0fa616c5121222ff5e0b9387329b1f38ceccd724dcb unknown_commands=0
2026-12-01 18:42:17 UTC  DONE  all conditions hold
```
