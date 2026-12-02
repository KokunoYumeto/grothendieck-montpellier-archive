# How the run worked: Q138_07_138_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_07_138_038

Page: cote 138, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 12:43:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P01 (none (G01 x0.84)).

## The log

```
2026-12-02 12:17:55 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=14
2026-12-02 12:19:40 UTC  CROP  P02 P02_c01.jpg scan_box=386,162,899,382 size=700x300
2026-12-02 12:19:40 UTC  CROP  P03 P03_c01.jpg scan_box=357,408,605,510 size=700x288
2026-12-02 12:19:40 UTC  CROP  P03 P03_c02.jpg scan_box=1013,403,1459,526 size=700x193
2026-12-02 12:19:40 UTC  CROP  P03 P03_c03.jpg scan_box=1455,405,1666,535 size=700x431
2026-12-02 12:19:41 UTC  CROP  P04 P04_c01.jpg scan_box=314,511,443,585 size=700x402 on=G01
2026-12-02 12:19:41 UTC  CROP  P05 P05_c01.jpg scan_box=260,667,390,739 size=700x388
2026-12-02 12:19:41 UTC  CROP  P09 P09_c01.jpg scan_box=228,1301,508,1424 size=700x308
2026-12-02 12:19:41 UTC  CROP  P09 P09_c02.jpg scan_box=508,1277,847,1435 size=700x326
2026-12-02 12:19:42 UTC  CROP  P10 P10_c01.jpg scan_box=895,1303,1277,1405 size=700x187
2026-12-02 12:19:42 UTC  CROP  P11 P11_c01.jpg scan_box=422,1450,852,1660 size=700x342
2026-12-02 12:19:42 UTC  CROP  P12 P12_c01.jpg scan_box=546,1755,981,1911 size=700x251 on=page.jpg
2026-12-02 12:19:42 UTC  CROP  P13 P13_c01.jpg scan_box=231,1911,678,2043 size=700x207 on=page.jpg
2026-12-02 12:19:43 UTC  CROP  P14 P14_c01.jpg scan_box=719,2195,997,2323 size=700x322
2026-12-02 12:19:43 UTC  CROP  P15 P15_c01.jpg scan_box=1261,562,1351,678 size=543x700 on=G01
2026-12-02 12:19:43 UTC  CROP  P16 P16_c01.jpg scan_box=913,1242,1353,1335 size=700x148 on=G04
2026-12-02 12:19:43 UTC  CROP  P16 P16_c02.jpg scan_box=1252,1294,1659,1440 size=700x251 on=G04
2026-12-02 12:19:43 UTC  CROP  P17 P17_c01.jpg scan_box=911,1498,1349,1611 size=700x181 on=G04
2026-12-02 12:19:44 UTC  CROP  P17 P17_c02.jpg scan_box=994,1557,1627,1725 size=700x186 on=G04
2026-12-02 12:21:10 UTC  READINGS  places=14 letters=25 seen_sha256=48885a4805823e623de15cf664ee6c6fa72a105185b6b5fd670661f1f61fab45
2026-12-02 12:22:31 UTC  CROP  P02 P02_c02.jpg scan_box=432,197,517,264 size=700x552
2026-12-02 12:25:32 UTC  APPLY  places=14 changed=10 page_sha256=5616acf60256caeb4f74311c08dce39775d82857de21ef5d273548c9111cab40 answers_sha256=70235872effe1a40a0999d82515b874741313303aef420b5437bf5cdf520cf1e unknown_commands=0
2026-12-02 12:25:33 UTC  DONE  all conditions hold
2026-12-02 12:43:32 UTC  DONE  all conditions hold
```
