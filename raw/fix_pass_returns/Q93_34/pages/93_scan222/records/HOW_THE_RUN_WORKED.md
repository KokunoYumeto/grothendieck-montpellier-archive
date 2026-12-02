# How the run worked: Q93_34_93_222

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_34_93_222

Page: cote 93, scan 222. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:23 UTC.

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
| a letter | 10 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:30:45 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=26
2026-12-02 12:32:19 UTC  CROP  P01 P01_c01.jpg scan_box=651,191,918,261 size=700x184
2026-12-02 12:32:19 UTC  CROP  P02 P02_c01.jpg scan_box=1530,168,1653,283 size=700x654
2026-12-02 12:32:19 UTC  CROP  P03 P03_c01.jpg scan_box=744,231,1063,338 size=700x235
2026-12-02 12:32:19 UTC  CROP  P05 P05_c01.jpg scan_box=1554,417,1644,465 size=700x373
2026-12-02 12:32:19 UTC  CROP  P06 P06_c01.jpg scan_box=1158,420,1483,579 size=700x342
2026-12-02 12:32:20 UTC  CROP  P07 P07_c01.jpg scan_box=1376,444,1648,507 size=700x162
2026-12-02 12:32:20 UTC  CROP  P09 P09_c01.jpg scan_box=735,900,849,1044 size=554x700
2026-12-02 12:32:20 UTC  CROP  P10 P10_c01.jpg scan_box=955,964,1307,1096 size=700x262
2026-12-02 12:32:20 UTC  CROP  P10 P10_c02.jpg scan_box=1280,914,1658,1003 size=700x165
2026-12-02 12:32:20 UTC  CROP  P11 P11_c01.jpg scan_box=330,1186,495,1254 size=700x288
2026-12-02 12:32:21 UTC  CROP  P16 P16_c01.jpg scan_box=734,1407,973,1491 size=700x246
2026-12-02 12:32:21 UTC  CROP  P18 P18_c01.jpg scan_box=1242,1361,1490,1451 size=700x254
2026-12-02 12:32:21 UTC  CROP  P19 P19_c01.jpg scan_box=338,1539,574,1610 size=700x211
2026-12-02 12:32:21 UTC  CROP  P22 P22_c01.jpg scan_box=944,1715,1134,1849 size=700x494
2026-12-02 12:32:21 UTC  CROP  P24 P24_c01.jpg scan_box=1204,1871,1356,1971 size=700x461
2026-12-02 12:32:21 UTC  CROP  P26 P26_c01.jpg scan_box=633,1995,756,2071 size=700x433
2026-12-02 12:32:22 UTC  CROP  P26 P26_c02.jpg scan_box=757,1980,980,2100 size=700x377
2026-12-02 12:33:30 UTC  READINGS  places=15 letters=30 seen_sha256=d18221e182f95d697d80ef5eda1c11db1ee8973a1301f824e899c51582abf1ba
2026-12-02 12:35:56 UTC  APPLY  places=15 changed=4 page_sha256=e59b89beca3b859f97468d790f000e50447ebec28947f67095d4c0f64d58644d answers_sha256=1286d8be2452cce45b84d5a9d5920afdd8f1b5ff82dbc402e6a05220eda78565 unknown_commands=0
2026-12-02 12:35:56 UTC  DONE  all conditions hold
2026-12-02 13:01:23 UTC  DONE  all conditions hold
```
