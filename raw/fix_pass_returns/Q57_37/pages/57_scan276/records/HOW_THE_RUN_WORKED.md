# How the run worked: Q57_37_57_276

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_37_57_276

Page: cote 57, scan 276. Written by tools/done.py from out/progress.log, 2026-12-03 14:20:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:15:45 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=26
2026-12-03 14:16:51 UTC  CROP  P04 P04_c01.jpg scan_box=846,191,994,266 size=700x355
2026-12-03 14:16:52 UTC  CROP  P05 P05_c01.jpg scan_box=1145,194,1293,297 size=700x487
2026-12-03 14:16:52 UTC  CROP  P09 P09_c01.jpg scan_box=1193,455,1297,542 size=700x586
2026-12-03 14:16:52 UTC  CROP  P10 P10_c01.jpg scan_box=1116,577,1297,652 size=700x290
2026-12-03 14:16:53 UTC  CROP  P11 P11_c01.jpg scan_box=1409,571,1619,680 size=700x363
2026-12-03 14:16:53 UTC  CROP  P14 P14_c01.jpg scan_box=770,764,1134,842 size=700x150
2026-12-03 14:16:54 UTC  CROP  P15 P15_c01.jpg scan_box=1454,831,1657,924 size=700x321
2026-12-03 14:16:54 UTC  CROP  P20 P20_c01.jpg scan_box=1078,1734,1259,1841 size=700x414
2026-12-03 14:16:54 UTC  CROP  P21 P21_c01.jpg scan_box=368,1840,508,1942 size=700x510
2026-12-03 14:16:55 UTC  CROP  P22 P22_c01.jpg scan_box=503,1831,694,1948 size=700x429
2026-12-03 14:16:55 UTC  CROP  P23 P23_c01.jpg scan_box=599,1969,879,2060 size=700x228
2026-12-03 14:16:55 UTC  CROP  P26 P26_c01.jpg scan_box=1086,2037,1410,2116 size=700x171
2026-12-03 14:16:56 UTC  CROP  P26 P26_c02.jpg scan_box=1545,2043,1671,2122 size=700x439
2026-12-03 14:16:56 UTC  CROP  P27 P27_c01.jpg scan_box=32,1666,199,1829 size=700x683 on=G05
2026-12-03 14:17:56 UTC  READINGS  places=14 letters=28 seen_sha256=5034c59af6e4d5b3c8eb148fab53a11d8e4cae40f6126c432afb5f6b30c65f56
2026-12-03 14:19:12 UTC  CROP  P07 P07_c01.jpg scan_box=1409,294,1582,374 size=700x324 on=G01
2026-12-03 14:19:13 UTC  CROP  X01 X01_c01.jpg scan_box=1129,1618,1536,1743 size=700x215 on=G05
2026-12-03 14:20:35 UTC  APPLY  places=14 changed=8 page_sha256=fca66f026f14b6ff6cb721e87fb380f5dc883f8d78d183325300f6e9dbf937fd answers_sha256=85967d3733031cc9237310547de6c0cf25bd0f567727e1889ee85d1186d0ce73 unknown_commands=0
2026-12-03 14:20:35 UTC  DONE  all conditions hold
```
