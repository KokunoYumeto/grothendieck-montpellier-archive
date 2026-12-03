# How the run worked: Q157x5_98_157-5_520

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_98_157-5_520

Page: cote 157-5, scan 520. Written by tools/done.py from out/progress.log, 2026-12-03 15:30:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:08 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=31
2026-12-03 15:24:09 UTC  CROP  P01 P01_c01.jpg scan_box=237,81,460,163 size=700x257
2026-12-03 15:24:09 UTC  CROP  P04 P04_c01.jpg scan_box=245,199,322,269 size=700x636
2026-12-03 15:24:09 UTC  CROP  P06 P06_c01.jpg scan_box=1307,158,1420,242 size=700x520
2026-12-03 15:24:10 UTC  CROP  P07 P07_c01.jpg scan_box=243,288,381,431 size=676x700
2026-12-03 15:24:10 UTC  CROP  P07 P07_c02.jpg scan_box=409,270,600,377 size=700x392
2026-12-03 15:24:10 UTC  CROP  P10 P10_c01.jpg scan_box=440,812,659,911 size=700x316
2026-12-03 15:24:10 UTC  CROP  P11 P11_c01.jpg scan_box=885,883,1024,955 size=700x363
2026-12-03 15:24:11 UTC  CROP  P12 P12_c01.jpg scan_box=327,1092,449,1183 size=700x522
2026-12-03 15:24:11 UTC  CROP  P18 P18_c01.jpg scan_box=668,1262,985,1403 size=700x311
2026-12-03 15:24:11 UTC  CROP  P18 P18_c02.jpg scan_box=1065,1144,1618,1273 size=700x163
2026-12-03 15:24:11 UTC  CROP  P21 P21_c01.jpg scan_box=406,1635,553,1718 size=700x395
2026-12-03 15:24:12 UTC  CROP  P22 P22_c01.jpg scan_box=970,1581,1224,1664 size=700x229
2026-12-03 15:24:12 UTC  CROP  P24 P24_c01.jpg scan_box=813,1771,1056,1855 size=700x242
2026-12-03 15:24:12 UTC  CROP  P27 P27_c01.jpg scan_box=1306,1811,1640,1914 size=700x216
2026-12-03 15:24:12 UTC  CROP  P29 P29_c01.jpg scan_box=716,2162,1026,2255 size=700x210
2026-12-03 15:24:12 UTC  CROP  P31 P31_c01.jpg scan_box=879,2216,1516,2319 size=700x113
2026-12-03 15:25:22 UTC  CROP  P10 P10_c02.jpg scan_box=240,848,354,935 size=700x534
2026-12-03 15:25:22 UTC  CROP  P18 P18_c03.jpg scan_box=1070,1266,1545,1358 size=700x136
2026-12-03 15:26:22 UTC  READINGS  places=14 letters=14 seen_sha256=41512028d5c12ec7a1d19bf3465e16bae5124c9f0dda684cf50ed950eed58785
2026-12-03 15:27:51 UTC  CROP  P29 P29_c02.jpg scan_box=814,2176,898,2229 size=700x442
2026-12-03 15:29:01 UTC  CROP  P19 P19_c01.jpg scan_box=1263,1430,1438,1502 size=700x288 on=G04
2026-12-03 15:29:02 UTC  CROP  P02 P02_c01.jpg scan_box=704,98,805,164 size=700x457
2026-12-03 15:29:02 UTC  CROP  X01 X01_c01.jpg scan_box=280,1215,745,1342 size=700x191 on=G03
2026-12-03 15:30:46 UTC  APPLY  places=14 changed=10 page_sha256=c9c3c0dd6d2f0e7f9faf5de1c04a2b4be118ed1e32db1ba30e2f9bebf0199adb answers_sha256=bc3c5cd1926d72f0d1f9fcce5cb89ef50ae2cc34e9923799b45b915e73132458 unknown_commands=0
2026-12-03 15:30:46 UTC  DONE  all conditions hold
```
