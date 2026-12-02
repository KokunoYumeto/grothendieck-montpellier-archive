# How the run worked: Q93_36_93_232

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_36_93_232

Page: cote 93, scan 232. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:58:32 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=14
2026-12-02 12:59:31 UTC  CROP  P01 P01_c01.jpg scan_box=616,145,697,236 size=623x700
2026-12-02 12:59:31 UTC  CROP  P01 P01_c02.jpg scan_box=1456,151,1653,267 size=700x412
2026-12-02 12:59:32 UTC  CROP  P02 P02_c01.jpg scan_box=1121,352,1304,449 size=700x371
2026-12-02 12:59:33 UTC  CROP  P03 P03_c01.jpg scan_box=227,698,539,828 size=700x292 on=page.jpg
2026-12-02 12:59:34 UTC  CROP  P03 P03_c02.jpg scan_box=478,694,706,820 size=700x387 on=page.jpg
2026-12-02 12:59:35 UTC  CROP  P07 P07_c01.jpg scan_box=1253,1346,1572,1420 size=700x162
2026-12-02 12:59:36 UTC  CROP  P08 P08_c01.jpg scan_box=490,1491,694,1579 size=700x302
2026-12-02 12:59:37 UTC  CROP  P09 P09_c01.jpg scan_box=1214,1558,1423,1645 size=700x291
2026-12-02 12:59:38 UTC  CROP  P10 P10_c01.jpg scan_box=219,1659,626,1771 size=700x193 on=G05
2026-12-02 12:59:39 UTC  CROP  P11 P11_c01.jpg scan_box=550,1736,1005,1841 size=700x162
2026-12-02 12:59:39 UTC  CROP  P14 P14_c01.jpg scan_box=560,1967,1006,2076 size=700x171
2026-12-02 12:59:40 UTC  CROP  P15 P15_c01.jpg scan_box=801,417,1226,520 size=700x170 on=page.jpg
2026-12-02 12:59:41 UTC  CROP  P15 P15_c02.jpg scan_box=1123,406,1560,524 size=700x189 on=page.jpg
2026-12-02 13:00:32 UTC  CROP  P01 P01_c03.jpg scan_box=1507,159,1674,266 size=700x449 on=page.jpg
2026-12-02 13:01:14 UTC  READINGS  places=10 letters=19 seen_sha256=ffe0c5ba4746316da7dfd1ff2b0c30b159cc86173b10edb63fc3da9dbee65478
2026-12-02 13:04:22 UTC  APPLY  places=10 changed=9 page_sha256=8bdb9d2208b2e359128ecfb9b82322096444f20a0e0c6053bc87704b75814a86 answers_sha256=70ebe91dc7062538130bd8789838e01c89ec80d890c02e36dab52da26abca4c4 unknown_commands=0
2026-12-02 13:04:24 UTC  DONE  all conditions hold
2026-12-02 13:29:02 UTC  DONE  all conditions hold
```
