# How the run worked: FIXA16_43_196

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA16_43_196

Page: cote 43, scan 196. Written by tools/done.py from out/progress.log, 2026-12-01 11:33:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:50:54 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=13
2026-12-01 10:51:13 UTC  CROP  P01 P01_c01.jpg scan_box=1295,101,1374,173 size=700x638
2026-12-01 10:51:14 UTC  CROP  P03 P03_c01.jpg scan_box=356,290,532,364 size=700x294
2026-12-01 10:51:14 UTC  CROP  P04 P04_c01.jpg scan_box=1279,285,1379,367 size=700x574
2026-12-01 10:51:14 UTC  CROP  P04 P04_c02.jpg scan_box=1602,300,1758,392 size=700x413
2026-12-01 10:51:15 UTC  CROP  P05 P05_c01.jpg scan_box=882,553,1007,627 size=700x414
2026-12-01 10:51:15 UTC  CROP  P05 P05_c02.jpg scan_box=1538,531,1654,616 size=700x513
2026-12-01 10:51:41 UTC  CROP  P05 P05_c03.jpg scan_box=364,557,764,672 size=700x201
2026-12-01 10:51:41 UTC  CROP  P05 P05_c04.jpg scan_box=1045,545,1478,651 size=700x171
2026-12-01 10:51:41 UTC  CROP  P05 P05_c05.jpg scan_box=1114,599,1759,650 size=700x55
2026-12-01 10:51:42 UTC  CROP  P05 P05_c06.jpg scan_box=68,612,395,797 size=700x396 on=page.jpg
2026-12-01 10:51:42 UTC  CROP  P06 P06_c01.jpg scan_box=304,594,508,711 size=700x401
2026-12-01 10:51:43 UTC  CROP  P07 P07_c01.jpg scan_box=634,619,877,690 size=700x205
2026-12-01 10:51:54 UTC  CROP  P08 P08_c01.jpg scan_box=986,599,1165,679 size=700x313
2026-12-01 10:51:54 UTC  CROP  P10 P10_c01.jpg scan_box=790,746,1158,843 size=700x185
2026-12-01 10:51:55 UTC  CROP  P10 P10_c02.jpg scan_box=1438,663,1760,770 size=700x233
2026-12-01 10:51:55 UTC  CROP  P11 P11_c01.jpg scan_box=1400,760,1753,822 size=700x123
2026-12-01 10:51:55 UTC  CROP  P12 P12_c01.jpg scan_box=331,957,618,1063 size=700x259
2026-12-01 10:51:56 UTC  CROP  P13 P13_c01.jpg scan_box=417,1210,620,1300 size=700x310
2026-12-01 10:52:14 UTC  CROP  P05 P05_c07.jpg scan_box=1126,587,1270,649 size=700x301
2026-12-01 10:52:15 UTC  CROP  P05 P05_c08.jpg scan_box=976,403,1196,468 size=700x207
2026-12-01 10:52:15 UTC  CROP  P07 P07_c02.jpg scan_box=779,634,886,683 size=700x321
2026-12-01 10:52:16 UTC  CROP  P09 P09_c01.jpg scan_box=1198,644,1427,684 size=700x122
2026-12-01 10:52:16 UTC  CROP  P02 P02_c01.jpg scan_box=1358,191,1586,269 size=700x239
2026-12-01 10:52:38 UTC  READINGS  places=13 letters=20 seen_sha256=8413832bf4bedbff24f24a0cac822c434e98eea96274ef1d089bff1c5c21bf18
2026-12-01 10:52:50 UTC  CROP  P06 P06_c02.jpg scan_box=76,604,455,797 size=700x356 on=page.jpg
2026-12-01 10:53:32 UTC  APPLY  places=13 changed=6 page_sha256=efacb9f878a72383fa1f7fe9fa280be9de79463894c402901264706d3b9ff41b answers_sha256=2e794572e094e31a6fca1c19c0ec39c5b18f013c575292e3d24bf27d366c0080 unknown_commands=0
2026-12-01 10:53:53 UTC  DONE  all conditions hold
2026-12-01 11:33:58 UTC  DONE  all conditions hold
```
