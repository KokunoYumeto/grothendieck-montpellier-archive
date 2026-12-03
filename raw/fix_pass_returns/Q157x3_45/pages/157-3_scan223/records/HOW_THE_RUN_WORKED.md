# How the run worked: Q157x3_45_157-3_223

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_45_157-3_223

Page: cote 157-3, scan 223. Written by tools/done.py from out/progress.log, 2026-12-03 19:04:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:46:33 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=14
2026-12-03 18:47:25 UTC  CROP  P05 P05_c01.jpg scan_box=981,1133,1202,1250 size=700x371
2026-12-03 18:47:25 UTC  CROP  P05 P05_c02.jpg scan_box=794,1246,1169,1350 size=700x194
2026-12-03 18:47:25 UTC  CROP  P06 P06_c01.jpg scan_box=466,1480,885,1572 size=700x154
2026-12-03 18:47:25 UTC  CROP  P08 P08_c01.jpg scan_box=474,1724,844,1865 size=700x267
2026-12-03 18:47:25 UTC  CROP  P11 P11_c01.jpg scan_box=1045,2071,1302,2150 size=700x215
2026-12-03 18:47:26 UTC  CROP  P12 P12_c01.jpg scan_box=1386,2061,1596,2140 size=700x263
2026-12-03 18:47:26 UTC  CROP  P15 P15_c01.jpg scan_box=15,453,475,947 size=652x700 on=G02
2026-12-03 18:47:26 UTC  CROP  P16 P16_c01.jpg scan_box=13,1614,519,2311 size=508x700 on=M01
2026-12-03 18:47:26 UTC  CROP  P16 P16_c02.jpg scan_box=356,1525,1063,2124 size=700x593 on=M01
2026-12-03 18:48:25 UTC  READINGS  places=7 letters=7 seen_sha256=41d7e9fd4876d96885bd36bfd3d7c38164eb7820a344efb221a739ce64a1489a
2026-12-03 18:49:23 UTC  CROP  P05 P05_c03.jpg scan_box=186,1235,278,1328 size=692x700
2026-12-03 18:49:23 UTC  CROP  P06 P06_c02.jpg scan_box=917,1501,1169,1634 size=700x369
2026-12-03 18:50:34 UTC  APPLY  places=7 changed=7 page_sha256=01309f64b1136741fe467acec5362fe789af2645897425e09f23cf68ae6c6e3a answers_sha256=b1bac4914b10eb77d6cbad51844f857fb2043ba6ab11d9ff8390ecde3e6a788f unknown_commands=0
2026-12-03 18:50:34 UTC  DONE  all conditions hold
2026-12-03 19:04:53 UTC  DONE  all conditions hold
```
