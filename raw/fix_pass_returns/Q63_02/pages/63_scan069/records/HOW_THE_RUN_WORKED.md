# How the run worked: Q63_02_63_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63_02_63_069

Page: cote 63, scan 69. Written by tools/done.py from out/progress.log, 2026-12-02 13:46:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:11:44 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=10
2026-12-02 13:12:55 UTC  CROP  P01 P01_c01.jpg scan_box=348,63,478,116 size=700x285
2026-12-02 13:12:56 UTC  CROP  P01 P01_c02.jpg scan_box=960,59,1136,129 size=700x278
2026-12-02 13:12:56 UTC  CROP  P01 P01_c03.jpg scan_box=251,241,450,334 size=700x327
2026-12-02 13:12:56 UTC  CROP  P01 P01_c04.jpg scan_box=730,498,1193,646 size=700x224
2026-12-02 13:12:56 UTC  CROP  P02 P02_c01.jpg scan_box=178,557,342,597 size=700x171
2026-12-02 13:12:56 UTC  CROP  P03 P03_c01.jpg scan_box=422,775,744,911 size=700x296
2026-12-02 13:12:57 UTC  CROP  P03 P03_c02.jpg scan_box=934,557,1404,794 size=700x353 on=page.jpg
2026-12-02 13:12:57 UTC  CROP  P04 P04_c01.jpg scan_box=383,970,555,1021 size=700x208
2026-12-02 13:12:57 UTC  CROP  P05 P05_c01.jpg scan_box=592,956,914,1022 size=700x143 on=G03
2026-12-02 13:12:57 UTC  CROP  P06 P06_c01.jpg scan_box=680,1132,926,1293 size=700x458
2026-12-02 13:12:57 UTC  CROP  P07 P07_c01.jpg scan_box=634,1427,882,1601 size=700x491
2026-12-02 13:12:57 UTC  CROP  P07 P07_c02.jpg scan_box=1357,1356,1515,1431 size=700x332
2026-12-02 13:12:58 UTC  CROP  P08 P08_c01.jpg scan_box=1092,1529,1399,1595 size=700x150
2026-12-02 13:12:58 UTC  CROP  P09 P09_c01.jpg scan_box=1231,1668,1389,1744 size=700x337
2026-12-02 13:12:58 UTC  CROP  P10 P10_c01.jpg scan_box=142,1812,251,1875 size=700x405
2026-12-02 13:14:26 UTC  READINGS  places=10 letters=19 seen_sha256=cda92dfb9fffd0d018a576dc644efe1ba7af9a414ce919ff4329501b09c06e1e
2026-12-02 13:15:07 UTC  CROP  P01 P01_c05.jpg scan_box=300,85,801,197 size=700x156
2026-12-02 13:16:38 UTC  APPLY  places=10 changed=2 page_sha256=49c5ade1485504f615414a3a37ce0556ed2cce5d21035fda312e8a0d83f51695 answers_sha256=03bd248ada7ff848a36e49504d796c5187b12badc77a5dc70a463661ae8dfc9c unknown_commands=0
2026-12-02 13:16:39 UTC  DONE  all conditions hold
2026-12-02 13:46:45 UTC  DONE  all conditions hold
```
