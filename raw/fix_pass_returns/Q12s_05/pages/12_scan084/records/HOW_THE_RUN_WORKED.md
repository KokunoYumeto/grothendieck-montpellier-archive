# How the run worked: Q12s_05_12_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_05_12_084

Page: cote 12, scan 84. Written by tools/done.py from out/progress.log, 2026-12-02 16:04:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:59:46 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=17
2026-12-02 16:00:52 UTC  CROP  P03 P03_c01.jpg scan_box=330,394,615,483 size=700x219
2026-12-02 16:00:52 UTC  CROP  P07 P07_c01.jpg scan_box=769,876,875,974 size=700x647
2026-12-02 16:00:52 UTC  CROP  P08 P08_c01.jpg scan_box=1058,874,1399,960 size=700x177
2026-12-02 16:00:52 UTC  CROP  P12 P12_c01.jpg scan_box=1480,1482,1630,1576 size=700x439 on=G04
2026-12-02 16:00:52 UTC  CROP  P13 P13_c01.jpg scan_box=1330,1548,1604,1653 size=700x268
2026-12-02 16:00:53 UTC  CROP  P17 P17_c01.jpg scan_box=652,1982,1214,2079 size=700x121
2026-12-02 16:01:54 UTC  READINGS  places=6 letters=8 seen_sha256=0a66a9e879ccfdfc6a90efc3b1a734e6212ecc9e362642702719e4390b914149
2026-12-02 16:03:23 UTC  CROP  X01 X01_c01.jpg scan_box=1292,959,1508,1038 size=700x256 on=G03
2026-12-02 16:04:31 UTC  APPLY  places=6 changed=5 page_sha256=a4ff454451c277d13494093558dfdcc55386efb062031b63348315995d2c1111 answers_sha256=5608d4405f39d7e343c7f8d690e0c3a1dfaac50e5d55a216a7540731129755b2 unknown_commands=0
2026-12-02 16:04:31 UTC  DONE  all conditions hold
```
