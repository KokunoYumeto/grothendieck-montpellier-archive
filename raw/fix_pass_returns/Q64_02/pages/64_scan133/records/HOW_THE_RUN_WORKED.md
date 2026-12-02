# How the run worked: Q64_02_64_133

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_02_64_133

Page: cote 64, scan 133. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:42:08 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=30
2026-12-02 11:43:28 UTC  CROP  P01 P01_c01.jpg scan_box=253,57,641,132 size=700x135
2026-12-02 11:43:28 UTC  CROP  P02 P02_c01.jpg scan_box=732,100,856,163 size=700x356
2026-12-02 11:43:28 UTC  CROP  P03 P03_c01.jpg scan_box=342,148,426,219 size=700x592
2026-12-02 11:43:29 UTC  CROP  P05 P05_c01.jpg scan_box=1042,233,1140,298 size=700x464
2026-12-02 11:43:29 UTC  CROP  P07 P07_c01.jpg scan_box=840,261,1003,329 size=700x292
2026-12-02 11:43:29 UTC  CROP  P07 P07_c02.jpg scan_box=1176,261,1589,332 size=700x120
2026-12-02 11:43:29 UTC  CROP  P09 P09_c01.jpg scan_box=653,456,877,566 size=700x344
2026-12-02 11:43:29 UTC  CROP  P12 P12_c01.jpg scan_box=354,685,501,772 size=700x414
2026-12-02 11:43:30 UTC  CROP  P13 P13_c01.jpg scan_box=844,643,1191,747 size=700x210
2026-12-02 11:43:30 UTC  CROP  P14 P14_c01.jpg scan_box=869,760,980,824 size=700x404
2026-12-02 11:43:30 UTC  CROP  P16 P16_c01.jpg scan_box=1301,729,1569,824 size=700x248
2026-12-02 11:43:30 UTC  CROP  P17 P17_c01.jpg scan_box=684,865,747,928 size=700x700
2026-12-02 11:43:30 UTC  CROP  P19 P19_c01.jpg scan_box=548,1144,650,1250 size=674x700
2026-12-02 11:43:31 UTC  CROP  P19 P19_c02.jpg scan_box=715,1136,970,1269 size=700x365
2026-12-02 11:43:31 UTC  CROP  P24 P24_c01.jpg scan_box=1233,1542,1571,1606 size=700x133
2026-12-02 11:43:31 UTC  CROP  P27 P27_c01.jpg scan_box=645,1995,1011,2083 size=700x168
2026-12-02 11:43:31 UTC  CROP  P28 P28_c01.jpg scan_box=1043,2013,1153,2073 size=700x382
2026-12-02 11:43:31 UTC  CROP  P29 P29_c01.jpg scan_box=630,2110,986,2181 size=700x140
2026-12-02 11:43:32 UTC  CROP  P30 P30_c01.jpg scan_box=622,2177,1001,2258 size=700x150
2026-12-02 11:43:32 UTC  CROP  P30 P30_c02.jpg scan_box=763,2240,1289,2338 size=700x130
2026-12-02 11:43:32 UTC  CROP  P31 P31_c01.jpg scan_box=3,3,335,291 size=700x607 on=page.jpg
2026-12-02 11:43:32 UTC  CROP  P32 P32_c01.jpg scan_box=0,235,419,678 size=662x700 on=page.jpg
2026-12-02 11:45:12 UTC  READINGS  places=20 letters=39 seen_sha256=8915cd544cfe194e8fdaab83c79ce9977daf1161c447873f08338f07caf39694
2026-12-02 11:46:49 UTC  CROP  P02 P02_c02.jpg scan_box=1467,108,1674,166 size=700x196
2026-12-02 11:46:50 UTC  CROP  P19 P19_c03.jpg scan_box=243,1173,354,1250 size=700x486
2026-12-02 11:46:50 UTC  CROP  P30 P30_c03.jpg scan_box=904,2228,1116,2307 size=700x261
2026-12-02 11:46:50 UTC  CROP  P07 P07_c03.jpg scan_box=766,263,1207,339 size=700x121
2026-12-02 11:49:27 UTC  APPLY  places=20 changed=11 page_sha256=1797131de4fef5f0f600521b5ee982c39624305d59790e8895a74236f5e11d71 answers_sha256=35f0dd6e74503f932c6a92d6553ddda0eced35a660a082a6094e03576193b4c7 unknown_commands=0
2026-12-02 11:49:27 UTC  DONE  all conditions hold
2026-12-02 12:04:20 UTC  DONE  all conditions hold
```
