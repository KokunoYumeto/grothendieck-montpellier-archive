# How the run worked: R83_07_83_112

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R83_07_83_112

Page: cote 83, scan 112. Written by tools/done.py from out/progress.log, 2026-12-01 18:11:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:05:10 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=15
2026-12-01 18:06:08 UTC  CROP  P02 P02_c01.jpg scan_box=508,599,826,711 size=700x247
2026-12-01 18:06:08 UTC  CROP  P04 P04_c01.jpg scan_box=313,837,695,944 size=700x196
2026-12-01 18:06:09 UTC  CROP  P05 P05_c01.jpg scan_box=921,822,1223,908 size=700x199
2026-12-01 18:06:09 UTC  CROP  P06 P06_c01.jpg scan_box=491,938,838,1077 size=700x280
2026-12-01 18:06:09 UTC  CROP  P09 P09_c01.jpg scan_box=1434,1184,1574,1259 size=700x375
2026-12-01 18:06:09 UTC  CROP  P10 P10_c01.jpg scan_box=1341,1303,1483,1410 size=700x527
2026-12-01 18:06:10 UTC  CROP  P11 P11_c01.jpg scan_box=584,1460,729,1556 size=700x463
2026-12-01 18:06:10 UTC  CROP  P12 P12_c01.jpg scan_box=298,1525,718,1606 size=700x135
2026-12-01 18:06:10 UTC  CROP  P14 P14_c01.jpg scan_box=484,1581,976,1721 size=700x199
2026-12-01 18:06:11 UTC  CROP  P14 P14_c02.jpg scan_box=970,1529,1475,1677 size=700x205
2026-12-01 18:06:11 UTC  CROP  P15 P15_c01.jpg scan_box=844,1615,1079,1698 size=700x247
2026-12-01 18:06:11 UTC  CROP  P16 P16_c01.jpg scan_box=1247,1586,1547,1707 size=700x282
2026-12-01 18:06:11 UTC  CROP  P17 P17_c01.jpg scan_box=1195,1713,1642,1835 size=700x191
2026-12-01 18:06:12 UTC  CROP  P17 P17_c02.jpg scan_box=780,1716,958,1845 size=700x507
2026-12-01 18:06:12 UTC  CROP  P19 P19_c01.jpg scan_box=356,2122,949,2254 size=700x156
2026-12-01 18:06:13 UTC  CROP  P20 P20_c01.jpg scan_box=1415,2112,1671,2244 size=700x361
2026-12-01 18:07:32 UTC  READINGS  places=14 letters=27 seen_sha256=9b67c5fcc79f88551df04d378725925314110dd48f1716499ad3fb428a96ecd8
2026-12-01 18:09:22 UTC  APPLY  places=14 changed=1 page_sha256=c29da17621fa41bebc60d95a0887affbaa09c118891e5b420656f78980ed4666 answers_sha256=2ee208f43f516421cf9da561eeb1cea606fff6fdf1a4e82bbd96d05a4be90afd unknown_commands=0
2026-12-01 18:09:22 UTC  DONE  all conditions hold
2026-12-01 18:10:43 UTC  READINGS  places=14 letters=27 seen_sha256=2e59f84614c375b75ac5a07a574d2ab7855c4aa6cfd5d0568b1334597e0b6b49
2026-12-01 18:10:43 UTC  APPLY  places=14 changed=1 page_sha256=c29da17621fa41bebc60d95a0887affbaa09c118891e5b420656f78980ed4666 answers_sha256=2ee208f43f516421cf9da561eeb1cea606fff6fdf1a4e82bbd96d05a4be90afd unknown_commands=0
2026-12-01 18:10:43 UTC  DONE  all conditions hold
2026-12-01 18:11:18 UTC  DONE  all conditions hold
```
