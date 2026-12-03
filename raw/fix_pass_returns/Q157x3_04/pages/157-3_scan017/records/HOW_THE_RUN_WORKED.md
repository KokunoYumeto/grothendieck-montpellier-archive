# How the run worked: Q157x3_04_157-3_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_04_157-3_017

Page: cote 157-3, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P02 (none (G01 x1.00)).

## The log

```
2026-12-03 15:27:11 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=23
2026-12-03 15:28:15 UTC  CROP  P03 P03_c01.jpg scan_box=1354,190,1477,252 size=700x353
2026-12-03 15:28:15 UTC  CROP  P06 P06_c01.jpg scan_box=1246,486,1496,565 size=700x221
2026-12-03 15:28:15 UTC  CROP  P07 P07_c01.jpg scan_box=779,589,983,675 size=700x295
2026-12-03 15:28:15 UTC  CROP  P09 P09_c01.jpg scan_box=843,691,1080,793 size=700x301
2026-12-03 15:28:16 UTC  CROP  P11 P11_c01.jpg scan_box=1012,892,1123,962 size=700x441
2026-12-03 15:28:16 UTC  CROP  P15 P15_c01.jpg scan_box=293,1288,520,1399 size=700x342
2026-12-03 15:28:16 UTC  CROP  P17 P17_c01.jpg scan_box=949,1216,1100,1349 size=700x617
2026-12-03 15:28:16 UTC  CROP  P21 P21_c01.jpg scan_box=1134,2057,1351,2129 size=700x232 on=G04
2026-12-03 15:28:17 UTC  CROP  P23 P23_c01.jpg scan_box=308,2274,704,2333 size=700x104
2026-12-03 15:28:17 UTC  CROP  P23 P23_c02.jpg scan_box=825,2240,953,2309 size=700x377
2026-12-03 15:28:17 UTC  CROP  P23 P23_c03.jpg scan_box=1182,2198,1400,2287 size=700x286
2026-12-03 15:28:36 UTC  CROP  P17 P17_c02.jpg scan_box=1109,1565,1300,1742 size=700x649
2026-12-03 15:29:18 UTC  READINGS  places=10 letters=10 seen_sha256=e9c7aa0dcb6e0c6d088084c0282925a6bd1ccb04cd7d200375a7abca4921cf2e
2026-12-03 15:31:13 UTC  CROP  X01 X01_c01.jpg scan_box=998,1797,1285,1884 size=700x212 on=G04
2026-12-03 15:32:00 UTC  APPLY  places=10 changed=10 page_sha256=0895a55d43f1364c46cc5ba18d41f1d96a08a44c5cd28b3bc027282e606b718c answers_sha256=a86901acb58c757dd290daa46e547b4a4c35375b3b54b2b22fdf3f7d58c1fa62 unknown_commands=0
2026-12-03 15:32:00 UTC  DONE  all conditions hold
```
