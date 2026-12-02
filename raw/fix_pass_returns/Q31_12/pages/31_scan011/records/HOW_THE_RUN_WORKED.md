# How the run worked: Q31_12_31_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_12_31_011

Page: cote 31, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 12:54:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 1 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:43:54 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=14
2026-12-02 12:45:22 UTC  CROP  P02 P02_c01.jpg scan_box=970,122,1047,194 size=700x655
2026-12-02 12:45:23 UTC  CROP  P03 P03_c01.jpg scan_box=1031,189,1243,269 size=700x264
2026-12-02 12:45:23 UTC  CROP  P04 P04_c01.jpg scan_box=1060,259,1281,389 size=700x412
2026-12-02 12:45:23 UTC  CROP  P05 P05_c01.jpg scan_box=1076,630,1281,711 size=700x277
2026-12-02 12:45:23 UTC  CROP  P06 P06_c01.jpg scan_box=649,722,876,807 size=700x262
2026-12-02 12:45:24 UTC  CROP  P07 P07_c01.jpg scan_box=570,1018,722,1151 size=700x612
2026-12-02 12:45:24 UTC  CROP  P07 P07_c02.jpg scan_box=978,1016,1246,1139 size=700x321
2026-12-02 12:45:24 UTC  CROP  P08 P08_c01.jpg scan_box=1427,1139,1597,1212 size=700x301
2026-12-02 12:45:24 UTC  CROP  P09 P09_c01.jpg scan_box=579,1239,798,1341 size=700x326
2026-12-02 12:45:24 UTC  CROP  P10 P10_c01.jpg scan_box=938,1290,1228,1395 size=700x253
2026-12-02 12:45:25 UTC  CROP  P12 P12_c01.jpg scan_box=213,1734,356,1858 size=700x607
2026-12-02 12:45:25 UTC  CROP  P14 P14_c01.jpg scan_box=515,1857,786,1950 size=700x240
2026-12-02 12:45:25 UTC  CROP  P14 P14_c02.jpg scan_box=513,1911,870,2034 size=700x241
2026-12-02 12:45:25 UTC  CROP  P14 P14_c03.jpg scan_box=862,1878,1463,2007 size=700x150
2026-12-02 12:45:26 UTC  CROP  P14 P14_c04.jpg scan_box=524,2011,1263,2124 size=700x107
2026-12-02 12:45:26 UTC  CROP  P16 P16_c01.jpg scan_box=1430,340,1687,464 size=700x338 on=page.jpg
2026-12-02 12:47:26 UTC  READINGS  places=12 letters=21 seen_sha256=63adf2a87e11e503358743e156267c1d3622d28420afc7a5c37bb256552c7a83
2026-12-02 12:49:39 UTC  CROP-REFUSED  P16 used=16 cap=16
2026-12-02 12:49:40 UTC  CROP  X01 X01_c01.jpg scan_box=878,703,1155,793 size=700x227 on=G02
2026-12-02 12:49:40 UTC  CROP  X02 X02_c01.jpg scan_box=1283,623,1547,710 size=700x231 on=G02
2026-12-02 12:52:26 UTC  APPLY  places=12 changed=8 page_sha256=a6e1ed55eb7cf848e2d75a638816ffaa8194a4ba3ac05ff06c96be6cb19f873d answers_sha256=63a199533e67943e5f7746007342752a7f3e063646142bbad9b65437d79848c2 unknown_commands=0
2026-12-02 12:52:27 UTC  DONE  all conditions hold
2026-12-02 12:54:01 UTC  DONE  all conditions hold
```
