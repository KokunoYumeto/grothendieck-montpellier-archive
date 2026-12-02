# How the run worked: Q94_04_94_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_04_94_024

Page: cote 94, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:59:02 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=15
2026-12-02 12:00:06 UTC  CROP  P03 P03_c01.jpg scan_box=1489,406,1572,470 size=700x540
2026-12-02 12:00:07 UTC  CROP  P04 P04_c01.jpg scan_box=256,625,453,952 size=422x700
2026-12-02 12:00:07 UTC  CROP  P05 P05_c01.jpg scan_box=985,650,1048,726 size=580x700
2026-12-02 12:00:07 UTC  CROP  P07 P07_c01.jpg scan_box=1402,665,1563,768 size=700x448
2026-12-02 12:00:07 UTC  CROP  P08 P08_c01.jpg scan_box=966,785,1424,875 size=700x138
2026-12-02 12:00:07 UTC  CROP  P09 P09_c01.jpg scan_box=616,909,694,983 size=700x664
2026-12-02 12:00:07 UTC  CROP  P10 P10_c01.jpg scan_box=1189,862,1369,937 size=700x292
2026-12-02 12:00:08 UTC  CROP  P13 P13_c01.jpg scan_box=412,1507,571,1607 size=700x440
2026-12-02 12:00:08 UTC  CROP  P14 P14_c01.jpg scan_box=268,1749,509,1867 size=700x343
2026-12-02 12:00:08 UTC  CROP  P14 P14_c02.jpg scan_box=514,1740,712,1842 size=700x361
2026-12-02 12:00:08 UTC  CROP  P15 P15_c01.jpg scan_box=754,1830,1024,1921 size=700x236
2026-12-02 12:00:08 UTC  CROP  X01 X01_c01.jpg scan_box=883,139,1041,228 size=700x394 on=G01
2026-12-02 12:01:48 UTC  READINGS  places=10 letters=19 seen_sha256=b65097487f5aabc7d854454abe910aa38c9edc4b6af70a33178dfe435d00e86e
2026-12-02 12:02:52 UTC  CROP  P10 P10_c02.jpg scan_box=1203,872,1287,921 size=700x408
2026-12-02 12:03:38 UTC  APPLY  places=10 changed=4 page_sha256=3b87575429ecd34455fc0e39879443c129de8b71e229798ed0f754a4f6d689bb answers_sha256=d1ca480b51a851a4da4f0cf62d0c8c63fbff0f336493b59b91120768465e5354 unknown_commands=0
2026-12-02 12:03:39 UTC  DONE  all conditions hold
2026-12-02 12:05:56 UTC  DONE  all conditions hold
```
