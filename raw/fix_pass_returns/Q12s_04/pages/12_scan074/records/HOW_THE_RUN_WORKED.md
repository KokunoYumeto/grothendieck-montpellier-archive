# How the run worked: Q12s_04_12_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_04_12_074

Page: cote 12, scan 74. Written by tools/done.py from out/progress.log, 2026-12-02 16:30:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:26:16 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=16
2026-12-02 16:26:28 UTC  CROP  P01 P01_c01.jpg scan_box=978,90,1122,160 size=700x340
2026-12-02 16:26:29 UTC  CROP  P03 P03_c01.jpg scan_box=345,156,779,257 size=700x163
2026-12-02 16:26:29 UTC  CROP  P04 P04_c01.jpg scan_box=1077,138,1640,268 size=700x162
2026-12-02 16:26:30 UTC  CROP  P06 P06_c01.jpg scan_box=1350,458,1610,544 size=700x232
2026-12-02 16:26:30 UTC  CROP  P10 P10_c01.jpg scan_box=725,1235,956,1341 size=700x321
2026-12-02 16:26:30 UTC  CROP  P11 P11_c01.jpg scan_box=1091,1507,1462,1637 size=700x245
2026-12-02 16:26:31 UTC  CROP  P11 P11_c02.jpg scan_box=1434,1427,1662,1633 size=700x632
2026-12-02 16:26:31 UTC  CROP  P14 P14_c01.jpg scan_box=796,1748,945,1852 size=700x489
2026-12-02 16:26:32 UTC  CROP  P15 P15_c01.jpg scan_box=1497,1731,1654,1836 size=700x468
2026-12-02 16:26:32 UTC  CROP  P16 P16_c01.jpg scan_box=855,1845,1087,1967 size=700x368
2026-12-02 16:26:40 UTC  CROP  P16 P16_c02.jpg scan_box=1109,1841,1426,1958 size=700x258 on=G03
2026-12-02 16:27:06 UTC  READINGS  places=9 letters=11 seen_sha256=5349524df16c97f848f95cd253d7d5152c19c97041c57f246944c0e4bc749100
2026-12-02 16:28:43 UTC  APPLY-STOPPED  row P01: the choice is open, so the reading is a doubt mark \unsure{a|b} with the readings the ink allows, the favoured first; it is '\deleted{d\illegible{1}}'.
2026-12-02 16:28:53 UTC  APPLY  places=9 changed=6 page_sha256=4a64566c40f35f256563edb4b0ac92f52cfe7a1b6a8b2081adc0ec9e69e7967b answers_sha256=7955311d039abd6071761f87b01eb5264135a12bf4e4785c51336186ed5cd8ee unknown_commands=0
2026-12-02 16:28:53 UTC  DONE  all conditions hold
2026-12-02 16:30:02 UTC  DONE  all conditions hold
```
