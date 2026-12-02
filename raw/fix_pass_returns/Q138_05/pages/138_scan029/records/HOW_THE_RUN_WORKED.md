# How the run worked: Q138_05_138_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_05_138_029

Page: cote 138, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:00:27 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=15
2026-12-02 13:02:19 UTC  CROP  P01 P01_c01.jpg scan_box=516,78,768,221 size=700x397
2026-12-02 13:02:19 UTC  CROP  P01 P01_c02.jpg scan_box=773,93,1017,177 size=700x241
2026-12-02 13:02:19 UTC  CROP  P04 P04_c01.jpg scan_box=685,809,1021,964 size=700x323
2026-12-02 13:02:19 UTC  CROP  P04 P04_c02.jpg scan_box=1315,834,1606,931 size=700x233
2026-12-02 13:02:20 UTC  CROP  P05 P05_c01.jpg scan_box=286,942,442,1017 size=700x337
2026-12-02 13:02:20 UTC  CROP  P06 P06_c01.jpg scan_box=526,950,948,1037 size=700x144
2026-12-02 13:02:20 UTC  CROP  P07 P07_c01.jpg scan_box=660,1012,883,1141 size=700x405
2026-12-02 13:02:20 UTC  CROP  P07 P07_c02.jpg scan_box=937,1144,1336,1240 size=700x168
2026-12-02 13:02:20 UTC  CROP  P07 P07_c03.jpg scan_box=765,1258,1227,1356 size=700x148
2026-12-02 13:02:21 UTC  CROP  P07 P07_c04.jpg scan_box=743,1353,948,1432 size=700x270
2026-12-02 13:02:21 UTC  CROP  P08 P08_c01.jpg scan_box=493,1444,679,1611 size=700x628
2026-12-02 13:02:21 UTC  CROP  P08 P08_c02.jpg scan_box=909,1603,1232,1705 size=700x221
2026-12-02 13:02:21 UTC  CROP  P09 P09_c01.jpg scan_box=602,1755,1022,1827 size=700x120
2026-12-02 13:02:21 UTC  CROP  P10 P10_c01.jpg scan_box=894,1855,1002,1956 size=700x655
2026-12-02 13:02:22 UTC  CROP  P11 P11_c01.jpg scan_box=781,2069,1301,2181 size=700x151
2026-12-02 13:02:22 UTC  CROP  P12 P12_c01.jpg scan_box=852,2174,949,2242 size=700x491
2026-12-02 13:02:22 UTC  CROP  P13 P13_c01.jpg scan_box=784,2240,923,2336 size=700x483
2026-12-02 13:02:22 UTC  CROP  P15 P15_c01.jpg scan_box=1434,2263,1634,2345 size=700x287
2026-12-02 13:04:46 UTC  READINGS  places=12 letters=22 seen_sha256=509220961c7eca65dc0b21cc24bcfdbd46da79fed29631ea6217366c3379dab2
2026-12-02 13:08:46 UTC  APPLY  places=12 changed=9 page_sha256=6439778c1104b5fa4473db4f824b34080d44391f591c3728a4c01c5d52cabc8c answers_sha256=37da965c5a8869cbcc9c8f799fc47020ef751e4c3f9c81e3a86068d6ecddf0d5 unknown_commands=0
2026-12-02 13:08:46 UTC  DONE  all conditions hold
2026-12-02 13:17:05 UTC  DONE  all conditions hold
2026-12-02 13:18:49 UTC  DONE  all conditions hold
```
