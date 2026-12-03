# How the run worked: Q157x5_55_157-5_277

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_55_157-5_277

Page: cote 157-5, scan 277. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:14:28 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=15
2026-12-03 20:14:45 UTC  CROP  P04 P04_c01.jpg scan_box=265,777,403,926 size=648x700
2026-12-03 20:14:45 UTC  CROP  P05 P05_c01.jpg scan_box=630,797,1276,967 size=700x184
2026-12-03 20:14:45 UTC  CROP  P06 P06_c01.jpg scan_box=1048,924,1251,1047 size=700x424
2026-12-03 20:14:45 UTC  CROP  P09 P09_c01.jpg scan_box=1230,1095,1561,1231 size=700x288
2026-12-03 20:14:46 UTC  CROP  P10 P10_c01.jpg scan_box=324,1641,1016,1835 size=700x196
2026-12-03 20:14:46 UTC  CROP  P11 P11_c01.jpg scan_box=1266,1641,1444,1779 size=700x543
2026-12-03 20:14:46 UTC  CROP  P14 P14_c01.jpg scan_box=1268,1942,1605,2079 size=700x285
2026-12-03 20:14:46 UTC  CROP  P15 P15_c01.jpg scan_box=718,2258,951,2343 size=700x255
2026-12-03 20:14:46 UTC  CROP  P17 P17_c01.jpg scan_box=31,773,355,977 size=700x441 on=page.jpg
2026-12-03 20:14:46 UTC  CROP  P19 P19_c01.jpg scan_box=31,1905,259,2073 size=700x516 on=page.jpg
2026-12-03 20:14:46 UTC  CROP  P16 P16_c01.jpg scan_box=27,127,538,714 size=609x700 on=page.jpg
2026-12-03 20:14:46 UTC  CROP  P18 P18_c01.jpg scan_box=7,916,466,1531 size=522x700 on=page.jpg
2026-12-03 20:14:59 UTC  CROP  X01 X01_c01.jpg scan_box=538,131,965,358 size=700x372 on=G01
2026-12-03 20:14:59 UTC  CROP  X02 X02_c01.jpg scan_box=183,944,291,1076 size=573x700 on=page.jpg
2026-12-03 20:15:13 UTC  READINGS  places=10 letters=10 seen_sha256=cab2730839922a3bee22e26c4477a8fe44bf75c5e2b62f336c9886dbd9862f61
2026-12-03 20:15:56 UTC  APPLY  places=10 changed=10 page_sha256=cf5957b2d19a507b36812963d6ce89d3c7d79d843f418dca43cd77b5bd8acf53 answers_sha256=c41c17d3ebb2d0d4688e40a1fb247800607f0157457a3a8f64d71a4772d783ba unknown_commands=0
2026-12-03 20:15:56 UTC  DONE  all conditions hold
2026-12-03 20:18:49 UTC  DONE  all conditions hold
```
