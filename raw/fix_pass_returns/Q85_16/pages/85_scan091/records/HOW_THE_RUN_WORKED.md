# How the run worked: Q85_16_85_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_16_85_091

Page: cote 85, scan 91. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:59:47 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=12
2026-12-02 12:00:52 UTC  CROP  P01 P01_c01.jpg scan_box=878,61,1149,129 size=700x176
2026-12-02 12:00:52 UTC  CROP  P02 P02_c01.jpg scan_box=1460,137,1557,217 size=700x577 on=G01
2026-12-02 12:00:53 UTC  CROP  P04 P04_c01.jpg scan_box=845,265,953,350 size=700x551
2026-12-02 12:00:53 UTC  CROP  P06 P06_c01.jpg scan_box=710,522,840,598 size=700x409
2026-12-02 12:00:53 UTC  CROP  P07 P07_c01.jpg scan_box=1231,532,1294,602 size=630x700 on=G02
2026-12-02 12:00:53 UTC  CROP  P08 P08_c01.jpg scan_box=280,605,496,736 size=700x425
2026-12-02 12:00:54 UTC  CROP  P09 P09_c01.jpg scan_box=629,598,963,730 size=700x277
2026-12-02 12:00:54 UTC  CROP  P10 P10_c01.jpg scan_box=1318,592,1658,722 size=700x268
2026-12-02 12:00:54 UTC  CROP  P11 P11_c01.jpg scan_box=1159,684,1501,784 size=700x205
2026-12-02 12:00:54 UTC  CROP  P11 P11_c02.jpg scan_box=998,857,1278,966 size=700x272
2026-12-02 12:00:55 UTC  CROP  P12 P12_c01.jpg scan_box=705,1011,930,1168 size=700x488
2026-12-02 12:00:55 UTC  CROP  P12 P12_c02.jpg scan_box=592,1154,1087,1323 size=700x239
2026-12-02 12:01:56 UTC  READINGS  places=9 letters=18 seen_sha256=9e75afd5a5a7e484a984b065e93ddae01dddb47a5d28aeed7e35fd3826e27b23
2026-12-02 12:04:17 UTC  APPLY  places=9 changed=5 page_sha256=9ef05d4ae45358bc3f7ad66dc320365c02bd050a81a576e3aa718d9c91fcefc9 answers_sha256=46cf42f1d7e0892e9e90e0766dc28b595849a7b0512e36e6549b17fead2abc79 unknown_commands=0
2026-12-02 12:04:17 UTC  DONE  all conditions hold
2026-12-02 12:07:19 UTC  DONE  all conditions hold
```
