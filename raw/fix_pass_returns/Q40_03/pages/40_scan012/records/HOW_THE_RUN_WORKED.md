# How the run worked: Q40_03_40_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_03_40_012

Page: cote 40, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 19:04:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 18:44:33 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=16
2026-12-02 18:45:24 UTC  CROP  P01 P01_c01.jpg scan_box=413,49,488,111 size=700x579
2026-12-02 18:45:25 UTC  CROP  P03 P03_c01.jpg scan_box=1002,151,1101,226 size=700x530
2026-12-02 18:45:26 UTC  CROP  P04 P04_c01.jpg scan_box=1156,243,1381,326 size=700x258
2026-12-02 18:45:27 UTC  CROP  P06 P06_c01.jpg scan_box=1169,340,1312,411 size=700x348
2026-12-02 18:45:28 UTC  CROP  P07 P07_c01.jpg scan_box=1320,338,1568,410 size=700x203
2026-12-02 18:45:29 UTC  CROP  P08 P08_c01.jpg scan_box=747,426,937,503 size=700x284
2026-12-02 18:45:30 UTC  CROP  P09 P09_c01.jpg scan_box=828,732,1119,842 size=700x265
2026-12-02 18:45:31 UTC  CROP  P10 P10_c01.jpg scan_box=682,890,823,964 size=700x367
2026-12-02 18:45:32 UTC  CROP  P11 P11_c01.jpg scan_box=958,1081,1101,1165 size=700x411
2026-12-02 18:45:33 UTC  CROP  P11 P11_c02.jpg scan_box=787,1202,972,1316 size=700x431 on=page.jpg
2026-12-02 18:45:33 UTC  CROP  P12 P12_c01.jpg scan_box=595,1477,802,1538 size=700x206
2026-12-02 18:45:34 UTC  CROP  P13 P13_c01.jpg scan_box=658,1546,783,1635 size=700x498
2026-12-02 18:45:35 UTC  CROP  P18 P18_c01.jpg scan_box=3,491,216,621 size=700x427 on=page.jpg
2026-12-02 18:46:32 UTC  READINGS  places=13 letters=23 seen_sha256=8327fb1746ea0d482a4ed2488c752b24c3be502f1f1104102b7ce06ab1fc9be0
2026-12-02 18:47:35 UTC  CROP  P18 P18_c02.jpg scan_box=1581,531,1637,598 size=585x700 on=G01
2026-12-02 18:47:35 UTC  CROP  X01 X01_c01.jpg scan_box=1019,1712,1449,1818 size=700x173 on=G04
2026-12-02 18:47:36 UTC  CROP  X02 X02_c01.jpg scan_box=429,1292,1728,1407 size=700x62 on=page.jpg
2026-12-02 18:49:24 UTC  APPLY  places=13 changed=9 page_sha256=ee74bc8cf58bf42c7c0504a148fc345d0292970a86b12096f71d0e7f4b574d5e answers_sha256=4c82c59523253449dc0865d482f5f8e41dcbdeb2442b938f9df01e9bd7c44082 unknown_commands=0
2026-12-02 18:49:24 UTC  DONE  all conditions hold
2026-12-02 19:04:22 UTC  DONE  all conditions hold
```
