# How the run worked: Q87_06_87_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_06_87_033

Page: cote 87, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 14 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:11:24 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=36
2026-12-02 09:13:31 UTC  CROP  P01 P01_c01.jpg scan_box=597,30,742,101 size=700x343
2026-12-02 09:13:31 UTC  CROP  P02 P02_c01.jpg scan_box=914,31,964,103 size=486x700
2026-12-02 09:13:31 UTC  CROP  P03 P03_c01.jpg scan_box=962,32,1120,102 size=700x310
2026-12-02 09:13:31 UTC  CROP  P04 P04_c01.jpg scan_box=603,101,749,181 size=700x384
2026-12-02 09:13:32 UTC  CROP  P05 P05_c01.jpg scan_box=961,102,1125,176 size=700x316
2026-12-02 09:13:32 UTC  CROP  P06 P06_c01.jpg scan_box=166,133,460,377 size=700x581
2026-12-02 09:13:32 UTC  CROP  P07 P07_c01.jpg scan_box=616,183,919,301 size=700x273
2026-12-02 09:13:32 UTC  CROP  P08 P08_c01.jpg scan_box=988,334,1135,432 size=700x467
2026-12-02 09:13:32 UTC  CROP  P09 P09_c01.jpg scan_box=639,572,709,620 size=700x480
2026-12-02 09:13:32 UTC  CROP  P10 P10_c01.jpg scan_box=637,627,906,716 size=700x232
2026-12-02 09:13:33 UTC  CROP  P12 P12_c01.jpg scan_box=1048,701,1214,799 size=700x413
2026-12-02 09:13:33 UTC  CROP  P14 P14_c01.jpg scan_box=866,942,1101,1028 size=700x256
2026-12-02 09:13:33 UTC  CROP  P16 P16_c01.jpg scan_box=555,1060,891,1142 size=700x171
2026-12-02 09:13:33 UTC  CROP  P19 P19_c01.jpg scan_box=1490,1071,1648,1144 size=700x323
2026-12-02 09:13:33 UTC  CROP  P20 P20_c01.jpg scan_box=276,1195,510,1270 size=700x224
2026-12-02 09:13:33 UTC  CROP  P22 P22_c01.jpg scan_box=881,1193,980,1249 size=700x396
2026-12-02 09:13:33 UTC  CROP  P25 P25_c01.jpg scan_box=328,1277,503,1384 size=700x428
2026-12-02 09:13:34 UTC  CROP  P26 P26_c01.jpg scan_box=1079,1259,1371,1346 size=700x209
2026-12-02 09:13:34 UTC  CROP  P28 P28_c01.jpg scan_box=1259,1355,1450,1437 size=700x301
2026-12-02 09:13:34 UTC  CROP  P29 P29_c01.jpg scan_box=629,1432,744,1523 size=700x554
2026-12-02 09:13:34 UTC  CROP  P30 P30_c01.jpg scan_box=762,1414,882,1511 size=700x566
2026-12-02 09:13:34 UTC  CROP  P31 P31_c01.jpg scan_box=196,1792,303,1879 size=700x569
2026-12-02 09:13:34 UTC  CROP  P34 P34_c01.jpg scan_box=1372,1819,1450,1876 size=700x512
2026-12-02 09:15:48 UTC  READINGS  places=23 letters=44 seen_sha256=01beeb98340afbcb796c235391f4140d578cc0671f8d3c2126c020de821e1198
2026-12-02 09:17:43 UTC  CROP  X01 X01_c01.jpg scan_box=924,418,984,480 size=677x700 on=G01
2026-12-02 09:19:14 UTC  APPLY  places=23 changed=5 page_sha256=0154d6eb6edbdc33b3572756f02f02adad035c7febc0f328b4ce8afcd64f3269 answers_sha256=2b7af4b329851de5918c3a1d3d8ecb3878487da788c5ccd45814dccd48eaf6d5 unknown_commands=0
2026-12-02 09:19:14 UTC  DONE  all conditions hold
2026-12-02 09:48:36 UTC  DONE  all conditions hold
```
