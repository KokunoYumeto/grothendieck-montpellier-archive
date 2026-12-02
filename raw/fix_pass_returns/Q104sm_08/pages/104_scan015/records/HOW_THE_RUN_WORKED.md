# How the run worked: Q104sm_08_104_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q104sm_08_104_015

Page: cote 104, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 15:48:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:02 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=12
2026-12-02 15:44:00 UTC  CROP  P01 P01_c01.jpg scan_box=279,299,475,431 size=700x471
2026-12-02 15:44:01 UTC  CROP  P02 P02_c01.jpg scan_box=642,423,792,552 size=700x602
2026-12-02 15:44:02 UTC  CROP  P02 P02_c02.jpg scan_box=968,389,1117,554 size=632x700
2026-12-02 15:44:02 UTC  CROP  P03 P03_c01.jpg scan_box=361,909,624,1033 size=700x330
2026-12-02 15:44:02 UTC  CROP  P04 P04_c01.jpg scan_box=799,896,1254,963 size=700x103
2026-12-02 15:44:03 UTC  CROP  P07 P07_c01.jpg scan_box=456,1225,740,1286 size=700x150
2026-12-02 15:44:03 UTC  CROP  P08 P08_c01.jpg scan_box=685,1238,980,1361 size=700x292
2026-12-02 15:44:04 UTC  CROP  P09 P09_c01.jpg scan_box=1339,1331,1499,1412 size=700x354
2026-12-02 15:44:04 UTC  CROP  P10 P10_c01.jpg scan_box=1201,1469,1664,1563 size=700x142
2026-12-02 15:44:05 UTC  CROP  P11 P11_c01.jpg scan_box=563,1801,821,1920 size=700x323
2026-12-02 15:44:05 UTC  CROP  P12 P12_c01.jpg scan_box=1280,1949,1546,2096 size=700x387
2026-12-02 15:45:17 UTC  READINGS  places=11 letters=18 seen_sha256=f47db0e8583e5961e7d56354b5086ac637198bf6f2b558ccdf5cf656d8820c6f
2026-12-02 15:46:02 UTC  CROP  P06 P06_c01.jpg scan_box=543,1025,635,1199 size=370x700
2026-12-02 15:46:03 UTC  CROP  P10 P10_c02.jpg scan_box=1558,1473,1664,1569 size=700x634
2026-12-02 15:48:00 UTC  APPLY  places=11 changed=4 page_sha256=ccc13458fb12ba8ad1d39626ed364ca2f28a2841a93eb24742be0481706167d0 answers_sha256=e4ea1902009d956dc89948830ef7606170489b4d0c6abc1a417ae1f863fdc575 unknown_commands=0
2026-12-02 15:48:00 UTC  DONE  all conditions hold
```
