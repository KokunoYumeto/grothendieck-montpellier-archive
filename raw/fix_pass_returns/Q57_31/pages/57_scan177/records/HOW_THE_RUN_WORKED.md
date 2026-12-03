# How the run worked: Q57_31_57_177

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_31_57_177

Page: cote 57, scan 177. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:19:46 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=21
2026-12-03 15:20:56 UTC  CROP  P04 P04_c01.jpg scan_box=717,262,819,322 size=700x412
2026-12-03 15:20:57 UTC  CROP  P05 P05_c01.jpg scan_box=1157,271,1440,344 size=700x181
2026-12-03 15:20:57 UTC  CROP  P07 P07_c01.jpg scan_box=1136,357,1439,445 size=700x203
2026-12-03 15:20:57 UTC  CROP  P09 P09_c01.jpg scan_box=1256,643,1418,744 size=700x436
2026-12-03 15:20:58 UTC  CROP  P10 P10_c01.jpg scan_box=1170,739,1671,823 size=700x117 on=page.jpg
2026-12-03 15:20:58 UTC  CROP  P11 P11_c01.jpg scan_box=912,898,1140,981 size=700x255
2026-12-03 15:20:59 UTC  CROP  P13 P13_c01.jpg scan_box=747,1263,1122,1319 size=700x105
2026-12-03 15:20:59 UTC  CROP  P16 P16_c01.jpg scan_box=966,1517,1094,1585 size=700x372
2026-12-03 15:21:00 UTC  CROP  P18 P18_c01.jpg scan_box=828,1582,1274,1644 size=700x97
2026-12-03 15:21:00 UTC  CROP  P20 P20_c01.jpg scan_box=1219,1751,1523,1836 size=700x196
2026-12-03 15:21:00 UTC  CROP  P21 P21_c01.jpg scan_box=1523,1768,1650,1836 size=700x375
2026-12-03 15:21:00 UTC  CROP  X01 X01_c01.jpg scan_box=363,1423,477,1530 size=700x657 on=G04
2026-12-03 15:21:01 UTC  CROP  X02 X02_c01.jpg scan_box=316,1483,763,1636 size=700x240 on=page.jpg
2026-12-03 15:22:05 UTC  READINGS  places=14 letters=28 seen_sha256=f7c9ce4cade638d8dda9167ce78ae83480ac8af1757dcd3cc12df4ed2c36e9eb
2026-12-03 15:24:30 UTC  APPLY  places=14 changed=7 page_sha256=2d42c40fce3eb70766d6e25e58af01e65b4a427710aa27d3e81c0d513df00f99 answers_sha256=42e12143827c4e1931963176416326b6d9f05b4c01e36b5f750c880dcfb88aed unknown_commands=0
2026-12-03 15:24:30 UTC  DONE  all conditions hold
```
