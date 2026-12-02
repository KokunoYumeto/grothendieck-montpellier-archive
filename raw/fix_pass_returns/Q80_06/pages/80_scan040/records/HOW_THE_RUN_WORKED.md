# How the run worked: Q80_06_80_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_06_80_040

Page: cote 80, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 12:20:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:53:04 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=21
2026-12-02 11:54:51 UTC  CROP  P02 P02_c01.jpg scan_box=760,142,1210,241 size=700x154
2026-12-02 11:54:51 UTC  CROP  P03 P03_c01.jpg scan_box=325,269,397,350 size=622x700
2026-12-02 11:54:52 UTC  CROP  P07 P07_c01.jpg scan_box=982,720,1118,791 size=700x365
2026-12-02 11:54:52 UTC  CROP  P08 P08_c01.jpg scan_box=1381,688,1646,787 size=700x262
2026-12-02 11:54:52 UTC  CROP  P10 P10_c01.jpg scan_box=1101,914,1215,997 size=700x510
2026-12-02 11:54:52 UTC  CROP  P11 P11_c01.jpg scan_box=598,1036,689,1119 size=700x638
2026-12-02 11:54:53 UTC  CROP  P12 P12_c01.jpg scan_box=834,1097,1127,1184 size=700x208
2026-12-02 11:54:53 UTC  CROP  P14 P14_c01.jpg scan_box=469,1395,565,1476 size=700x591
2026-12-02 11:54:53 UTC  CROP  P14 P14_c02.jpg scan_box=1038,1373,1238,1470 size=700x340
2026-12-02 11:54:53 UTC  CROP  P15 P15_c01.jpg scan_box=381,1518,451,1599 size=605x700
2026-12-02 11:54:53 UTC  CROP  P16 P16_c01.jpg scan_box=922,1508,1223,1586 size=700x181
2026-12-02 11:54:54 UTC  CROP  P17 P17_c01.jpg scan_box=378,1720,713,1815 size=700x199
2026-12-02 11:54:54 UTC  CROP  P18 P18_c01.jpg scan_box=242,1933,423,2035 size=700x394
2026-12-02 11:54:54 UTC  CROP  P19 P19_c01.jpg scan_box=1138,1987,1434,2078 size=700x215
2026-12-02 11:54:54 UTC  CROP  P22 P22_c01.jpg scan_box=18,1995,423,2340 size=700x596 on=G06
2026-12-02 11:54:54 UTC  CROP  P22 P22_c02.jpg scan_box=381,1750,891,1999 size=700x342 on=G05
2026-12-02 11:56:37 UTC  CROP  P22 P22_c03.jpg scan_box=211,1945,704,2246 size=700x427 on=G06
2026-12-02 11:59:00 UTC  READINGS  places=15 letters=28 seen_sha256=767d6c09a7cdf7477c64d1e3c4c73fe991d00f6e9e6b03a525cac220bc5d22f3
2026-12-02 12:04:40 UTC  APPLY  places=15 changed=10 page_sha256=032aa632636e25debcebdbdbb3de84de5f1d26181a760348d8b880a2641a6528 answers_sha256=903b3c97a053abced1987be296509f92033fb7c3f4e1d361faf033ea1601b994 unknown_commands=0
2026-12-02 12:04:40 UTC  DONE  all conditions hold
2026-12-02 12:20:07 UTC  DONE  all conditions hold
```
