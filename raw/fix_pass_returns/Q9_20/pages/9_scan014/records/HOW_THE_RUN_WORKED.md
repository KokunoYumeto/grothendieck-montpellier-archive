# How the run worked: Q9_20_9_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_20_9_014

Page: cote 9, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:25:23 UTC.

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
| a letter | 3 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:59:12 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=15
2026-12-02 12:00:05 UTC  CROP  P03 P03_c01.jpg scan_box=963,168,1332,229 size=700x116
2026-12-02 12:00:05 UTC  CROP  P04 P04_c01.jpg scan_box=1253,185,1406,234 size=700x224
2026-12-02 12:00:05 UTC  CROP  P05 P05_c01.jpg scan_box=321,538,386,587 size=700x528
2026-12-02 12:00:05 UTC  CROP  P07 P07_c01.jpg scan_box=1221,581,1506,660 size=700x194
2026-12-02 12:00:05 UTC  CROP  P09 P09_c01.jpg scan_box=343,747,441,804 size=700x407
2026-12-02 12:00:06 UTC  CROP  P12 P12_c01.jpg scan_box=1099,753,1267,800 size=700x196
2026-12-02 12:00:06 UTC  CROP  P13 P13_c01.jpg scan_box=770,776,857,879 size=591x700
2026-12-02 12:00:06 UTC  CROP  P15 P15_c01.jpg scan_box=1550,879,1667,946 size=700x401
2026-12-02 12:00:06 UTC  CROP  P16 P16_c01.jpg scan_box=34,561,220,748 size=696x700 on=page.jpg
2026-12-02 12:00:06 UTC  CROP  P01 P01_c01.jpg scan_box=1070,110,1161,181 size=700x546 on=G01
2026-12-02 12:00:07 UTC  CROP  P11 P11_c01.jpg scan_box=901,747,969,821 size=643x700 on=G02
2026-12-02 12:01:08 UTC  READINGS  places=9 letters=17 seen_sha256=897487851b6d71f086f03b900453676ad82bbab61792920f89c7971e63ab6bb9
2026-12-02 12:03:20 UTC  APPLY  places=9 changed=4 page_sha256=a1d4a23429b4233e8ea5b71cf53778f9f30fe23616649cd0962ea14c16086eb4 answers_sha256=ae1bccec5e5a6ea38adfe9d8e4802b57bf54f0629272c8f6a5d680f6d8f280f4 unknown_commands=0
2026-12-02 12:03:20 UTC  DONE  all conditions hold
2026-12-02 12:25:23 UTC  DONE  all conditions hold
```
