# How the run worked: Q142s_06_142_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_06_142_044

Page: cote 142, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 16:29:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:02:15 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=17
2026-12-02 16:03:52 UTC  CROP  P05 P05_c01.jpg scan_box=270,554,641,703 size=700x281
2026-12-02 16:03:52 UTC  CROP  P08 P08_c01.jpg scan_box=1388,891,1634,1011 size=700x341
2026-12-02 16:03:52 UTC  CROP  P10 P10_c01.jpg scan_box=815,994,981,1090 size=700x405
2026-12-02 16:03:52 UTC  CROP  P12 P12_c01.jpg scan_box=585,1287,1074,1373 size=700x123
2026-12-02 16:03:53 UTC  CROP  P13 P13_c01.jpg scan_box=878,1654,1008,1765 size=700x598
2026-12-02 16:03:53 UTC  CROP  P14 P14_c01.jpg scan_box=561,1795,647,1957 size=372x700
2026-12-02 16:03:53 UTC  CROP  P14 P14_c02.jpg scan_box=1223,1917,1659,2040 size=700x197
2026-12-02 16:03:53 UTC  CROP  P20 P20_c01.jpg scan_box=11,7,582,677 size=597x700 on=page.jpg
2026-12-02 16:03:53 UTC  CROP  P22 P22_c01.jpg scan_box=11,769,374,1534 size=332x700 on=page.jpg
2026-12-02 16:03:53 UTC  CROP  P25 P25_c01.jpg scan_box=7,1844,578,2347 size=700x617 on=page.jpg
2026-12-02 16:03:54 UTC  CROP  P25 P25_c02.jpg scan_box=211,2029,467,2330 size=595x700 on=M01
2026-12-02 16:05:50 UTC  CROP  P25 P25_c03.jpg scan_box=171,1868,482,2156 size=700x648 on=page.jpg
2026-12-02 16:05:51 UTC  CROP  P12 P12_c02.jpg scan_box=879,1288,999,1346 size=700x338 on=G03
2026-12-02 16:24:23 UTC  READINGS  places=10 letters=12 seen_sha256=f4efd50978bb58cd10d5f55cc002a57cb29dbb5d6ea7bd0ad509234af3a1cbbd
2026-12-02 16:25:49 UTC  APPLY  places=10 changed=5 page_sha256=2c2231d0a704e68c16299f002a477acd6753d5b3d983302654151c1c47d4f7bc answers_sha256=cc8e75e7c5823d49c0939706d427ce88a0294f1eab182ea6fe7a3ed4e3b74deb unknown_commands=0
2026-12-02 16:25:50 UTC  DONE  all conditions hold
2026-12-02 16:29:57 UTC  DONE  all conditions hold
```
