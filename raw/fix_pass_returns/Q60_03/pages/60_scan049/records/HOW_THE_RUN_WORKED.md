# How the run worked: Q60_03_60_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_03_60_049

Page: cote 60, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:20:30 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=14
2026-12-02 12:21:48 UTC  CROP  P02 P02_c01.jpg scan_box=764,131,915,215 size=700x389
2026-12-02 12:21:48 UTC  CROP  P03 P03_c01.jpg scan_box=576,278,765,363 size=700x315
2026-12-02 12:21:48 UTC  CROP  P03 P03_c02.jpg scan_box=1004,271,1268,380 size=700x289
2026-12-02 12:21:49 UTC  CROP  P04 P04_c01.jpg scan_box=939,603,1006,677 size=634x700
2026-12-02 12:21:49 UTC  CROP  P05 P05_c01.jpg scan_box=1019,602,1172,676 size=700x339
2026-12-02 12:21:49 UTC  CROP  P06 P06_c01.jpg scan_box=384,712,654,780 size=700x176
2026-12-02 12:21:49 UTC  CROP  P07 P07_c01.jpg scan_box=747,823,1232,911 size=700x127
2026-12-02 12:21:50 UTC  CROP  P08 P08_c01.jpg scan_box=923,1007,1078,1131 size=700x560
2026-12-02 12:21:50 UTC  CROP  P09 P09_c01.jpg scan_box=264,1461,695,1556 size=700x154
2026-12-02 12:21:50 UTC  CROP  P10 P10_c01.jpg scan_box=758,1585,1289,1709 size=700x163
2026-12-02 12:21:50 UTC  CROP  P11 P11_c01.jpg scan_box=473,1737,717,1854 size=700x336
2026-12-02 12:21:50 UTC  CROP  P12 P12_c01.jpg scan_box=927,1760,1008,1827 size=700x579
2026-12-02 12:21:51 UTC  CROP  P13 P13_c01.jpg scan_box=663,1830,916,1890 size=700x166
2026-12-02 12:21:51 UTC  CROP  P14 P14_c01.jpg scan_box=388,1891,675,1999 size=700x263
2026-12-02 12:21:51 UTC  CROP  P14 P14_c02.jpg scan_box=777,1878,1215,1994 size=700x185
2026-12-02 12:22:24 UTC  CROP  P08 P08_c02.jpg scan_box=568,1188,889,1344 size=700x340
2026-12-02 12:22:25 UTC  CROP  P10 P10_c02.jpg scan_box=1196,1566,1584,1707 size=700x254
2026-12-02 12:23:22 UTC  READINGS  places=14 letters=22 seen_sha256=bcd5d9f9032344360279d466de8e68bae807d2c564d93bbf466b1207b5b1fc23
2026-12-02 12:28:08 UTC  APPLY  places=14 changed=11 page_sha256=ae339d280f551b30590d6bac890ccd4ec89e22754e3fdd46ff23e24e061208a1 answers_sha256=2eb5fb73a8c6ae1782f94fbef5a63b1d38bb23c42e1fa255b51fb83257e2cc9c unknown_commands=0
2026-12-02 12:28:09 UTC  DONE  all conditions hold
2026-12-02 12:57:44 UTC  DONE  all conditions hold
```
