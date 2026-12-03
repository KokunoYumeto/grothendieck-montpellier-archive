# How the run worked: Q157x2_03_157-2_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_03_157-2_015

Page: cote 157-2, scan 15. Written by tools/done.py from out/progress.log, 2026-12-03 18:56:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P10 (none (G04 x0.73)).

## The log

```
2026-12-03 18:45:57 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=17
2026-12-03 18:46:59 UTC  CROP  P08 P08_c01.jpg scan_box=457,1360,691,1517 size=700x470
2026-12-03 18:46:59 UTC  CROP  P09 P09_c01.jpg scan_box=239,1639,408,1731 size=700x381
2026-12-03 18:46:59 UTC  CROP  P12 P12_c01.jpg scan_box=35,1768,556,1995 size=700x305
2026-12-03 18:46:59 UTC  CROP  P12 P12_c02.jpg scan_box=529,1772,1125,2059 size=700x337
2026-12-03 18:47:00 UTC  CROP  P12 P12_c03.jpg scan_box=1113,1731,1595,1948 size=700x315
2026-12-03 18:47:00 UTC  CROP  P12 P12_c04.jpg scan_box=41,1991,685,2164 size=700x188
2026-12-03 18:47:00 UTC  CROP  P13 P13_c01.jpg scan_box=1225,1984,1325,2070 size=700x602 on=G05
2026-12-03 18:47:00 UTC  CROP  P14 P14_c01.jpg scan_box=472,2147,699,2232 size=700x262
2026-12-03 18:47:00 UTC  CROP  P15 P15_c01.jpg scan_box=1200,2086,1557,2183 size=700x190
2026-12-03 18:47:00 UTC  CROP  P17 P17_c01.jpg scan_box=1407,2168,1632,2289 size=700x376
2026-12-03 18:48:26 UTC  READINGS  places=8 letters=8 seen_sha256=fd95bd9b1303ea39c6ae48172d5d42b4329d9924d11fb0eeaef57b673742fd19
2026-12-03 18:50:10 UTC  CROP  X01 X01_c01.jpg scan_box=508,307,648,380 size=700x365 on=G02
2026-12-03 18:50:10 UTC  CROP  X02 X02_c01.jpg scan_box=262,399,407,459 size=700x290 on=G02
2026-12-03 18:51:05 UTC  APPLY  places=8 changed=9 page_sha256=99f727566adeef2d322ef9ab9657aee2c957a6a4ab655eb30b551f9f51b17d5c answers_sha256=3addca90b92961f16bc7079a16fd37d06751b2e2ffb51904d2c18203f18f9ead unknown_commands=0
2026-12-03 18:51:05 UTC  DONE  all conditions hold
2026-12-03 18:56:50 UTC  DONE  all conditions hold
```
