# How the run worked: Q121_04_121_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_04_121_037

Page: cote 121, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: P13 (none (G06 x0.83)).

## The log

```
2026-12-02 11:32:13 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=17
2026-12-02 11:34:03 UTC  CROP  P01 P01_c01.jpg scan_box=665,44,916,132 size=700x245
2026-12-02 11:34:03 UTC  CROP  P03 P03_c01.jpg scan_box=352,499,437,569 size=700x576
2026-12-02 11:34:04 UTC  CROP  P04 P04_c01.jpg scan_box=424,567,767,680 size=700x231
2026-12-02 11:34:04 UTC  CROP  P04 P04_c02.jpg scan_box=768,564,1014,683 size=700x339
2026-12-02 11:34:04 UTC  CROP  P06 P06_c01.jpg scan_box=1128,740,1510,868 size=700x235
2026-12-02 11:34:04 UTC  CROP  P07 P07_c01.jpg scan_box=214,897,453,991 size=700x275
2026-12-02 11:34:04 UTC  CROP  P09 P09_c01.jpg scan_box=569,988,716,1069 size=700x386
2026-12-02 11:34:04 UTC  CROP  P10 P10_c01.jpg scan_box=738,1279,939,1349 size=700x244
2026-12-02 11:34:05 UTC  CROP  P11 P11_c01.jpg scan_box=1434,1737,1593,1840 size=700x453
2026-12-02 11:34:05 UTC  CROP  P12 P12_c01.jpg scan_box=1201,1861,1346,1926 size=700x314
2026-12-02 11:34:05 UTC  CROP  P14 P14_c01.jpg scan_box=1390,2019,1524,2097 size=700x407
2026-12-02 11:34:05 UTC  CROP  P15 P15_c01.jpg scan_box=641,2154,703,2209 size=700x621
2026-12-02 11:34:05 UTC  CROP  P16 P16_c01.jpg scan_box=708,2189,852,2269 size=700x389
2026-12-02 11:34:06 UTC  CROP  P17 P17_c01.jpg scan_box=965,2193,1041,2279 size=619x700
2026-12-02 11:34:06 UTC  CROP  P18 P18_c01.jpg scan_box=28,516,205,1046 size=234x700
2026-12-02 11:34:06 UTC  CROP  P18 P18_c02.jpg scan_box=28,72,205,569 size=249x700
2026-12-02 11:35:32 UTC  CROP  P18 P18_c03.jpg scan_box=72,729,152,829 size=560x700
2026-12-02 11:36:30 UTC  READINGS  places=15 letters=29 seen_sha256=eb5756f20b4323bef128af50c4c7645cf6e4f32357c0cd95bf04090b69c2d152
2026-12-02 11:37:44 UTC  CROP  P01 P01_c02.jpg scan_box=945,42,1201,118 size=700x208
2026-12-02 11:39:53 UTC  APPLY  places=15 changed=10 page_sha256=4bb48dea3b9f52ff25984dddeb9592da5628f6c9010de2576050929aab4c925b answers_sha256=2c6da88c719e8d6847ff51d6a69fc9b83593487bc92d91360ea29cfb211960d9 unknown_commands=0
2026-12-02 11:39:53 UTC  DONE  all conditions hold
2026-12-02 12:05:29 UTC  DONE  all conditions hold
```
