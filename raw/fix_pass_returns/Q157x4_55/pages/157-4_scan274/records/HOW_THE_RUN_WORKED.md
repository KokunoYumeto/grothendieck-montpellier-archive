# How the run worked: Q157x4_55_157-4_274

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_55_157-4_274

Page: cote 157-4, scan 274. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:23 UTC  PLACES  places=4 pictures=6 his=0 placed_by_map=6
2026-12-03 15:30:36 UTC  CROP  P01 P01_c01.jpg scan_box=407,155,527,351 size=429x700 on=page.jpg
2026-12-03 15:30:37 UTC  CROP  P04 P04_c01.jpg scan_box=1218,1718,1338,1789 size=700x414
2026-12-03 15:30:37 UTC  CROP  P05 P05_c01.jpg scan_box=936,1894,1065,1964 size=700x380
2026-12-03 15:30:37 UTC  CROP  P06 P06_c01.jpg scan_box=306,2197,377,2235 size=700x375
2026-12-03 15:31:27 UTC  READINGS  places=4 letters=4 seen_sha256=4c471b7b6c8617ca1852efa53203541f4d359141adcede0f3a68e374e9af80d7
2026-12-03 15:32:14 UTC  CROP  P01 P01_c02.jpg scan_box=1269,485,1350,536 size=700x441
2026-12-03 15:32:14 UTC  CROP  P04 P04_c02.jpg scan_box=1155,1725,1227,1768 size=700x418
2026-12-03 15:32:15 UTC  CROP  P05 P05_c02.jpg scan_box=629,1960,724,2000 size=700x295
2026-12-03 15:34:46 UTC  APPLY  places=4 changed=2 page_sha256=14a1033c33d18ca8f35d1ef93b0f9ab92228e227d44546b30813acc2189c8a19 answers_sha256=70b4dab8c3116bfd3d2ecb058803d1f82b3fed6f988c1918a25d15c5dbdd475d unknown_commands=0
2026-12-03 15:34:46 UTC  DONE  all conditions hold
```
