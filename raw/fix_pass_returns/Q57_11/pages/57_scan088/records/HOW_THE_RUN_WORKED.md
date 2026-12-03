# How the run worked: Q57_11_57_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_11_57_088

Page: cote 57, scan 88. Written by tools/done.py from out/progress.log, 2026-12-03 14:21:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:15:44 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=15
2026-12-03 14:17:03 UTC  CROP  P01 P01_c01.jpg scan_box=170,48,290,140 size=700x537
2026-12-03 14:17:03 UTC  CROP  P02 P02_c01.jpg scan_box=845,132,1006,187 size=700x239
2026-12-03 14:17:03 UTC  CROP  P03 P03_c01.jpg scan_box=522,188,678,277 size=700x399
2026-12-03 14:17:03 UTC  CROP  P04 P04_c01.jpg scan_box=346,263,707,329 size=700x128
2026-12-03 14:17:03 UTC  CROP  P05 P05_c01.jpg scan_box=393,328,698,416 size=700x202
2026-12-03 14:17:03 UTC  CROP  P06 P06_c01.jpg scan_box=236,441,563,780 size=675x700 on=page.jpg
2026-12-03 14:17:03 UTC  CROP  P07 P07_c01.jpg scan_box=546,520,1115,610 size=700x111
2026-12-03 14:17:04 UTC  CROP  P07 P07_c02.jpg scan_box=1147,502,1505,590 size=700x172
2026-12-03 14:17:04 UTC  CROP  P08 P08_c01.jpg scan_box=1477,592,1630,736 size=700x659
2026-12-03 14:17:04 UTC  CROP  P08 P08_c02.jpg scan_box=1238,686,1480,730 size=700x127 on=G04
2026-12-03 14:17:04 UTC  CROP  P09 P09_c01.jpg scan_box=718,743,900,842 size=700x381
2026-12-03 14:17:04 UTC  CROP  P09 P09_c02.jpg scan_box=707,834,956,939 size=700x295
2026-12-03 14:17:04 UTC  CROP  P10 P10_c01.jpg scan_box=475,1207,817,1313 size=700x217
2026-12-03 14:17:04 UTC  CROP  P11 P11_c01.jpg scan_box=250,1316,569,1399 size=700x182
2026-12-03 14:17:05 UTC  CROP  P12 P12_c01.jpg scan_box=561,1362,900,1556 size=700x401
2026-12-03 14:17:05 UTC  CROP  P13 P13_c01.jpg scan_box=530,1606,777,1721 size=700x326
2026-12-03 14:17:05 UTC  CROP  P13 P13_c02.jpg scan_box=847,1580,1030,1732 size=700x581
2026-12-03 14:17:05 UTC  CROP  P14 P14_c01.jpg scan_box=717,1734,956,1839 size=700x308
2026-12-03 14:17:05 UTC  CROP  P15 P15_c01.jpg scan_box=881,1821,1056,1971 size=700x600
2026-12-03 14:17:05 UTC  CROP  P16 P16_c01.jpg scan_box=197,566,324,708 size=626x700 on=page.jpg
2026-12-03 14:17:36 UTC  CROP  P08 P08_c03.jpg scan_box=1229,585,1476,710 size=700x354
2026-12-03 14:17:36 UTC  CROP  P09 P09_c03.jpg scan_box=764,969,861,1054 size=700x613 on=G04
2026-12-03 14:17:36 UTC  CROP  P10 P10_c02.jpg scan_box=1083,1056,1486,1160 size=700x181
2026-12-03 14:17:36 UTC  CROP  P14 P14_c02.jpg scan_box=402,1764,674,1965 size=700x517
2026-12-03 14:18:18 UTC  READINGS  places=16 letters=32 seen_sha256=aa59cf5ce347dd9f36c4d91a9348899b50688bfeb960b3f9fec08e2ef977a44d
2026-12-03 14:20:15 UTC  CROP  P09 P09_c04.jpg scan_box=618,778,717,819 size=700x290
2026-12-03 14:21:35 UTC  APPLY  places=16 changed=5 page_sha256=e6a8ae643006f4fd2090e08dff26b649ea754ba80b8d8534b545be2e4379d1c6 answers_sha256=dfb8a442138795b4845ea558fb79810e9e03392b7d00832d263218cfe70ece5d unknown_commands=0
2026-12-03 14:21:35 UTC  DONE  all conditions hold
```
