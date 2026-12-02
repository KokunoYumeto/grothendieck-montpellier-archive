# How the run worked: Q9_19_9_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_19_9_005

Page: cote 9, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:21:56 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=19
2026-12-02 12:22:38 UTC  CROP  P01 P01_c01.jpg scan_box=665,139,976,222 size=700x187
2026-12-02 12:22:39 UTC  CROP  P02 P02_c01.jpg scan_box=238,258,302,329 size=631x700
2026-12-02 12:22:39 UTC  CROP  P03 P03_c01.jpg scan_box=378,241,519,302 size=700x303
2026-12-02 12:22:39 UTC  CROP  P04 P04_c01.jpg scan_box=729,235,1021,312 size=700x185
2026-12-02 12:22:39 UTC  CROP  P06 P06_c01.jpg scan_box=1236,148,1664,272 size=700x203
2026-12-02 12:22:40 UTC  CROP  P07 P07_c01.jpg scan_box=438,328,691,416 size=700x243
2026-12-02 12:22:40 UTC  CROP  P08 P08_c01.jpg scan_box=451,407,692,489 size=700x238
2026-12-02 12:22:40 UTC  CROP  P10 P10_c01.jpg scan_box=848,513,1272,603 size=700x149
2026-12-02 12:22:40 UTC  CROP  P11 P11_c01.jpg scan_box=1151,564,1454,658 size=700x217
2026-12-02 12:22:41 UTC  CROP  P11 P11_c02.jpg scan_box=1434,554,1706,654 size=700x257
2026-12-02 12:22:41 UTC  CROP  P12 P12_c01.jpg scan_box=1122,660,1404,872 size=700x526
2026-12-02 12:22:41 UTC  CROP  P13 P13_c01.jpg scan_box=370,688,666,764 size=700x180
2026-12-02 12:22:41 UTC  CROP  P14 P14_c01.jpg scan_box=160,760,479,892 size=700x290
2026-12-02 12:22:41 UTC  CROP  P14 P14_c02.jpg scan_box=553,762,765,848 size=700x284
2026-12-02 12:22:42 UTC  CROP  P15 P15_c01.jpg scan_box=168,889,656,955 size=700x95
2026-12-02 12:22:42 UTC  CROP  P18 P18_c01.jpg scan_box=391,983,756,1077 size=700x180
2026-12-02 12:22:42 UTC  CROP  P18 P18_c02.jpg scan_box=1249,964,1538,1053 size=700x216 on=G02
2026-12-02 12:22:42 UTC  CROP  P20 P20_c01.jpg scan_box=1039,343,1115,404 size=700x562 on=G01
2026-12-02 12:23:53 UTC  READINGS  places=15 letters=30 seen_sha256=7ae54694aeea595a27d84df3d447c6d92f058d3cd57a63cb59e16afcdb2f2f3a
2026-12-02 12:26:43 UTC  CROP  P15 P15_c02.jpg scan_box=1134,775,1397,881 size=700x282
2026-12-02 12:28:30 UTC  APPLY  places=15 changed=9 page_sha256=3bce148bf6751577d08306c856848071f1b770ac6de43df6e5537ce81947f759 answers_sha256=23f787c035da95986bbdc8dabc778dec20aae743b67fc4a6707d0d0cfbf9d520 unknown_commands=0
2026-12-02 12:28:31 UTC  DONE  all conditions hold
2026-12-02 12:59:09 UTC  DONE  all conditions hold
```
