# How the run worked: FIXA64_83_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA64_83_069

Page: cote 83, scan 69. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:19:58 UTC  PLACES  places=16 pictures=2 his=0 placed_by_map=16
2026-12-01 15:20:11 UTC  CROP  P02 P02_c01.jpg scan_box=277,210,546,317 size=700x278
2026-12-01 15:20:11 UTC  CROP  P03 P03_c01.jpg scan_box=753,194,1000,283 size=700x252
2026-12-01 15:20:11 UTC  CROP  P04 P04_c01.jpg scan_box=813,299,917,385 size=700x579
2026-12-01 15:20:11 UTC  CROP  P05 P05_c01.jpg scan_box=893,408,1003,488 size=700x509
2026-12-01 15:20:11 UTC  CROP  P06 P06_c01.jpg scan_box=282,647,665,752 size=700x192
2026-12-01 15:20:11 UTC  CROP  P08 P08_c01.jpg scan_box=344,748,528,841 size=700x354
2026-12-01 15:20:11 UTC  CROP  P10 P10_c01.jpg scan_box=1319,697,1391,793 size=525x700
2026-12-01 15:20:12 UTC  CROP  P16 P16_c01.jpg scan_box=885,1152,1211,1260 size=700x232
2026-12-01 15:20:12 UTC  CROP  P18 P18_c01.jpg scan_box=1131,1233,1455,1343 size=700x238
2026-12-01 15:20:12 UTC  CROP  P19 P19_c01.jpg scan_box=457,1384,718,1483 size=700x266
2026-12-01 15:20:12 UTC  CROP  P21 P21_c01.jpg scan_box=796,1535,1096,1644 size=700x254
2026-12-01 15:20:12 UTC  CROP  P22 P22_c01.jpg scan_box=270,1722,344,1806 size=617x700
2026-12-01 15:20:12 UTC  CROP  P23 P23_c01.jpg scan_box=527,1680,613,1768 size=684x700
2026-12-01 15:20:12 UTC  CROP  P24 P24_c01.jpg scan_box=880,1635,1091,1724 size=700x295
2026-12-01 15:20:12 UTC  CROP  P25 P25_c01.jpg scan_box=895,1735,1136,1834 size=700x288
2026-12-01 15:20:12 UTC  CROP  P27 P27_c01.jpg scan_box=1484,1807,1618,1916 size=700x569
2026-12-01 15:20:35 UTC  READINGS  places=16 letters=28 seen_sha256=6e8ed36da0d2d0df77969c0e06b8c5d57a6207498a34c922d44df4ebafde427f
2026-12-01 15:20:54 UTC  CROP  P21 P21_c02.jpg scan_box=273,1593,731,1698 size=700x160
2026-12-01 15:20:54 UTC  CROP  P06 P06_c02.jpg scan_box=438,628,663,745 size=700x364
2026-12-01 15:20:54 UTC  CROP  P25 P25_c02.jpg scan_box=1022,1732,1145,1804 size=700x410
2026-12-01 15:21:39 UTC  APPLY  places=16 changed=3 page_sha256=252b71957b79ac24000b148502f9223fd506cb95fb7b5b3bd081651f0cdc326f answers_sha256=7055d329313d92fbb5f732cd904efc293ef70efe1ab79af68a64d89087643002 unknown_commands=0
2026-12-01 15:21:41 UTC  DONE  all conditions hold
2026-12-01 15:43:14 UTC  DONE  all conditions hold
2026-12-01 15:45:33 UTC  DONE  all conditions hold
```
