# How the run worked: Q67_16_67_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_16_67_092

Page: cote 67, scan 92. Written by tools/done.py from out/progress.log, 2026-12-03 09:01:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| PLAIN | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:44:33 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=11
2026-12-03 08:46:20 UTC  CROP  P01 P01_c01.jpg scan_box=133,82,707,140 size=700x71
2026-12-03 08:46:20 UTC  CROP  P03 P03_c01.jpg scan_box=1759,365,2273,472 size=700x146
2026-12-03 08:46:20 UTC  CROP  P04 P04_c01.jpg scan_box=2481,302,2657,382 size=700x318
2026-12-03 08:46:20 UTC  CROP  P05 P05_c01.jpg scan_box=1296,480,1659,606 size=700x243
2026-12-03 08:46:21 UTC  CROP  P06 P06_c01.jpg scan_box=1864,460,2302,543 size=700x133
2026-12-03 08:46:21 UTC  CROP  P07 P07_c01.jpg scan_box=2291,453,2988,641 size=700x189
2026-12-03 08:46:21 UTC  CROP  P08 P08_c01.jpg scan_box=2320,631,2759,789 size=700x252 on=G01
2026-12-03 08:46:21 UTC  CROP  P09 P09_c01.jpg scan_box=1431,1562,1975,1667 size=700x135
2026-12-03 08:46:21 UTC  CROP  P09 P09_c02.jpg scan_box=671,2078,1212,2210 size=700x171
2026-12-03 08:46:22 UTC  CROP  P09 P09_c03.jpg scan_box=935,1501,1491,1598 size=700x122
2026-12-03 08:46:22 UTC  CROP  P10 P10_c01.jpg scan_box=1437,1995,1636,2083 size=700x310
2026-12-03 08:46:22 UTC  CROP  P11 P11_c01.jpg scan_box=1379,2114,2022,2210 size=700x105
2026-12-03 08:46:22 UTC  CROP  P12 P12_c01.jpg scan_box=153,1636,527,1888 size=700x472 on=G03
2026-12-03 08:47:21 UTC  CROP  P08 P08_c02.jpg scan_box=2602,923,2920,1076 size=700x337
2026-12-03 08:47:21 UTC  CROP  P11 P11_c02.jpg scan_box=1612,2061,2032,2158 size=700x162
2026-12-03 08:47:21 UTC  CROP  P11 P11_c03.jpg scan_box=1712,2130,1955,2212 size=700x236
2026-12-03 08:48:06 UTC  READINGS  places=11 letters=20 seen_sha256=ab6359643b43ef7267f50d6bc466dc872bf66143a6e5a81a2c9ce9f17d563c9a
2026-12-03 08:49:19 UTC  CROP-REFUSED  P03 used=16 cap=16
2026-12-03 08:53:37 UTC  APPLY-STOPPED  rows P09 and P12 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:54:14 UTC  APPLY  places=11 changed=2 page_sha256=bda049ffde5b469cc997f196e4fda3ce4838273aa5d46d23272767d1fb91bdc9 answers_sha256=4d58c9aedec3c92894e6ad42f39a04195ee3d1c1e59eb1f109f7e7688a86f5cf unknown_commands=0
2026-12-03 08:54:14 UTC  DONE  all conditions hold
2026-12-03 09:01:53 UTC  DONE  all conditions hold
```
