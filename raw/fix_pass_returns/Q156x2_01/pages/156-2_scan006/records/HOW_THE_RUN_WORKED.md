# How the run worked: Q156x2_01_156-2_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_01_156-2_006

Page: cote 156-2, scan 6. Written by tools/done.py from out/progress.log, 2026-12-03 12:21:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:14:10 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=25
2026-12-03 12:15:14 UTC  CROP  P05 P05_c01.jpg scan_box=976,457,1087,537 size=700x505
2026-12-03 12:15:14 UTC  CROP  P07 P07_c01.jpg scan_box=810,860,962,950 size=700x414
2026-12-03 12:15:14 UTC  CROP  P08 P08_c01.jpg scan_box=426,905,774,1047 size=700x286
2026-12-03 12:15:15 UTC  CROP  P08 P08_c02.jpg scan_box=1045,846,1479,959 size=700x182
2026-12-03 12:15:15 UTC  CROP  P10 P10_c01.jpg scan_box=1331,840,1640,984 size=700x326
2026-12-03 12:15:15 UTC  CROP  P12 P12_c01.jpg scan_box=222,1070,400,1243 size=700x680
2026-12-03 12:15:15 UTC  CROP  P15 P15_c01.jpg scan_box=1433,1281,1659,1370 size=700x276
2026-12-03 12:15:15 UTC  CROP  P16 P16_c01.jpg scan_box=866,1410,1170,1550 size=700x322
2026-12-03 12:15:16 UTC  CROP  P18 P18_c01.jpg scan_box=673,1682,964,1773 size=700x219
2026-12-03 12:15:16 UTC  CROP  P19 P19_c01.jpg scan_box=699,1773,976,1874 size=700x255
2026-12-03 12:15:16 UTC  CROP  P21 P21_c01.jpg scan_box=1008,1856,1266,1936 size=700x217
2026-12-03 12:15:16 UTC  CROP  P22 P22_c01.jpg scan_box=677,2016,1210,2179 size=700x214
2026-12-03 12:15:16 UTC  CROP  P24 P24_c01.jpg scan_box=370,2177,737,2269 size=700x175
2026-12-03 12:15:16 UTC  CROP  P25 P25_c01.jpg scan_box=970,2133,1421,2247 size=700x177
2026-12-03 12:15:16 UTC  CROP  P26 P26_c01.jpg scan_box=450,824,1634,1024 size=700x118 on=page.jpg
2026-12-03 12:15:16 UTC  CROP  X01 X01_c01.jpg scan_box=632,96,823,189 size=700x341 on=G01
2026-12-03 12:15:17 UTC  CROP  X02 X02_c01.jpg scan_box=262,1981,520,2070 size=700x241 on=G05
2026-12-03 12:16:29 UTC  READINGS  places=16 letters=30 seen_sha256=f031c435870ebe61c73d3502bb5e60e156dd39b32dc1806bd99355bf2a8bfed8
2026-12-03 12:18:29 UTC  CROP  P10 P10_c02.jpg scan_box=237,1069,376,1168 size=700x499
2026-12-03 12:20:42 UTC  APPLY  places=16 changed=7 page_sha256=f002ca4dbb3c9dd6152f464ba86409c2288e84e0d88b1267c7ca127ff1d44654 answers_sha256=5dc2179dde56a2df9d528c558a0d4d68058817181c693358f904798a2fa8f468 unknown_commands=0
2026-12-03 12:20:42 UTC  DONE  all conditions hold
2026-12-03 12:21:14 UTC  DONE  all conditions hold
```
