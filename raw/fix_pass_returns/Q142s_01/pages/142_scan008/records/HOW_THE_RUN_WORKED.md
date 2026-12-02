# How the run worked: Q142s_01_142_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_01_142_008

Page: cote 142, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 16:01:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:55:55 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=16
2026-12-02 15:57:06 UTC  CROP  P01 P01_c01.jpg scan_box=917,72,1114,158 size=700x306
2026-12-02 15:57:06 UTC  CROP  P03 P03_c01.jpg scan_box=985,741,1481,852 size=700x157
2026-12-02 15:57:06 UTC  CROP  P03 P03_c02.jpg scan_box=264,844,948,1040 size=700x201
2026-12-02 15:57:06 UTC  CROP  P06 P06_c01.jpg scan_box=549,1235,874,1347 size=700x241
2026-12-02 15:57:07 UTC  CROP  P09 P09_c01.jpg scan_box=1196,1449,1568,1558 size=700x205
2026-12-02 15:57:07 UTC  CROP  P16 P16_c01.jpg scan_box=1424,2134,1663,2238 size=700x305
2026-12-02 15:57:07 UTC  CROP  P18 P18_c01.jpg scan_box=18,1472,456,1881 size=700x654 on=G03
2026-12-02 15:57:07 UTC  CROP  P18 P18_c02.jpg scan_box=264,1281,688,1626 size=700x570 on=G03
2026-12-02 15:59:23 UTC  READINGS  places=7 letters=8 seen_sha256=3bad38aa310b3ce4333f0102a552832236a6c92454715f24dda0429ce5fd0249
2026-12-02 16:00:40 UTC  CROP  X01 X01_c01.jpg scan_box=1109,1844,1521,1960 size=700x197 on=G03
2026-12-02 16:01:28 UTC  APPLY  places=7 changed=5 page_sha256=381a2c655d8e9984545a3b6be35e827add9b50e982784b4b76c9874af1061cf2 answers_sha256=bacb4a8879a76bd0d7a216c71c806f2e1294d00c22b844ccc00c5e09554e85db unknown_commands=0
2026-12-02 16:01:28 UTC  DONE  all conditions hold
```
