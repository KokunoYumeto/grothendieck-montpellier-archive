# How the run worked: Q73_04_73_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_04_73_023

Page: cote 73, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:15 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=10
2026-12-02 09:11:16 UTC  CROP  P02 P02_c01.jpg scan_box=247,65,807,204 size=700x174
2026-12-02 09:11:16 UTC  CROP  P03 P03_c01.jpg scan_box=601,218,1010,369 size=700x258
2026-12-02 09:11:16 UTC  CROP  P03 P03_c02.jpg scan_box=1426,259,1671,407 size=700x423
2026-12-02 09:11:16 UTC  CROP  P04 P04_c01.jpg scan_box=682,613,776,763 size=439x700
2026-12-02 09:11:17 UTC  CROP  P04 P04_c02.jpg scan_box=1350,614,1494,739 size=700x608
2026-12-02 09:11:17 UTC  CROP  P05 P05_c01.jpg scan_box=995,835,1253,992 size=700x426
2026-12-02 09:11:17 UTC  CROP  P05 P05_c02.jpg scan_box=1221,833,1603,946 size=700x207
2026-12-02 09:11:17 UTC  CROP  P06 P06_c01.jpg scan_box=951,1140,1283,1241 size=700x213
2026-12-02 09:11:17 UTC  CROP  P06 P06_c02.jpg scan_box=1549,1136,1673,1340 size=425x700
2026-12-02 09:11:17 UTC  CROP  P07 P07_c01.jpg scan_box=588,1406,715,1499 size=700x513
2026-12-02 09:11:18 UTC  CROP  P07 P07_c02.jpg scan_box=822,1385,1317,1498 size=700x160
2026-12-02 09:11:18 UTC  CROP  P08 P08_c01.jpg scan_box=1282,1621,1663,1737 size=700x213
2026-12-02 09:11:18 UTC  CROP  P09 P09_c01.jpg scan_box=370,1911,1085,2018 size=700x105
2026-12-02 09:11:18 UTC  CROP  P10 P10_c01.jpg scan_box=143,2128,240,2208 size=700x577
2026-12-02 09:11:18 UTC  CROP  P10 P10_c02.jpg scan_box=616,1984,1044,2138 size=700x252
2026-12-02 09:11:19 UTC  CROP  P10 P10_c03.jpg scan_box=1125,1965,1491,2132 size=700x319
2026-12-02 09:11:19 UTC  CROP  P10 P10_c04.jpg scan_box=746,2133,1051,2234 size=700x232
2026-12-02 09:11:53 UTC  CROP  P10 P10_c05.jpg scan_box=290,2000,641,2135 size=700x269
2026-12-02 09:11:53 UTC  CROP  P05 P05_c03.jpg scan_box=204,835,551,993 size=700x319
2026-12-02 09:12:38 UTC  READINGS  places=10 letters=19 seen_sha256=beba2d8655428a7db8c2a2414ff7097d4b62d84401e92245f9122797a8c1d728
2026-12-02 09:14:34 UTC  APPLY  places=10 changed=4 page_sha256=7c01c7f5887ea7a406052528c7edc5897f8f00adc27f523f9d1f1dd8aa196151 answers_sha256=cc087e02915813b759f03c185a6d12f2c8fe2866fb86306f4af2194652a2e4e5 unknown_commands=0
2026-12-02 09:14:34 UTC  DONE  all conditions hold
2026-12-02 09:34:22 UTC  DONE  all conditions hold
```
