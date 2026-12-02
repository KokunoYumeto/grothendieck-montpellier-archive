# How the run worked: Q69_01_69_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q69_01_69_017

Page: cote 69, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:35 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=11
2026-12-02 08:23:59 UTC  CROP  P01 P01_c01.jpg scan_box=19,19,272,124 size=700x291 on=page.jpg
2026-12-02 08:23:59 UTC  CROP  P03 P03_c01.jpg scan_box=547,44,1157,104 size=700x69
2026-12-02 08:23:59 UTC  CROP  P04 P04_c01.jpg scan_box=345,198,425,258 size=700x525
2026-12-02 08:23:59 UTC  CROP  P04 P04_c02.jpg scan_box=915,197,1200,336 size=700x341
2026-12-02 08:24:00 UTC  CROP  P07 P07_c01.jpg scan_box=1242,334,1327,387 size=700x436
2026-12-02 08:24:00 UTC  CROP  P08 P08_c01.jpg scan_box=1397,259,1629,346 size=700x262
2026-12-02 08:24:00 UTC  CROP  P09 P09_c01.jpg scan_box=500,393,565,449 size=700x603
2026-12-02 08:24:00 UTC  CROP  P10 P10_c01.jpg scan_box=944,392,1140,452 size=700x214
2026-12-02 08:24:00 UTC  CROP  P11 P11_c01.jpg scan_box=848,628,1162,733 size=700x234
2026-12-02 08:24:00 UTC  CROP  P11 P11_c02.jpg scan_box=617,723,994,789 size=700x123
2026-12-02 08:24:43 UTC  READINGS  places=8 letters=16 seen_sha256=9ba97e182fcfb98cd7c5977dc46d9de5eb47356e95c17956ad78718e4bfcf274
2026-12-02 08:25:40 UTC  CROP  P11 P11_c03.jpg scan_box=492,618,845,747 size=700x256
2026-12-02 08:27:08 UTC  APPLY  places=8 changed=5 page_sha256=23d2f0666759341618d322f71cbe741db04cfc16fb246f69d0588f8a83ee5d09 answers_sha256=d5eb2413fb162612f39c5d0baa3cd93c6035821f1e64e9c7447a5141e190a83a unknown_commands=0
2026-12-02 08:27:08 UTC  DONE  all conditions hold
2026-12-02 09:12:31 UTC  DONE  all conditions hold
```
