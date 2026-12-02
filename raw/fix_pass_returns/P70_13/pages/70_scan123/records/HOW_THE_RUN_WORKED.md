# How the run worked: P70_13_70_123

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_13_70_123

Page: cote 70, scan 123. Written by tools/done.py from out/progress.log, 2026-12-02 08:12:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 1 |
| kept, on a close-up | 15 |

Changed without a close-up: X01 (none (G02 x0.80)).

## The log

```
2026-12-01 18:42:44 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=21
2026-12-02 07:58:05 UTC  CROP  P01 P01_c01.jpg scan_box=330,70,404,133 size=700x596
2026-12-02 07:58:05 UTC  CROP  P02 P02_c01.jpg scan_box=721,157,839,231 size=700x439
2026-12-02 07:58:05 UTC  CROP  P03 P03_c01.jpg scan_box=213,213,303,314 size=624x700
2026-12-02 07:58:06 UTC  CROP  P04 P04_c01.jpg scan_box=332,232,429,299 size=700x484
2026-12-02 07:58:06 UTC  CROP  P05 P05_c01.jpg scan_box=727,233,856,312 size=700x429
2026-12-02 07:58:06 UTC  CROP  P07 P07_c01.jpg scan_box=1370,226,1541,316 size=700x368
2026-12-02 07:58:06 UTC  CROP  P08 P08_c01.jpg scan_box=538,413,701,498 size=700x365
2026-12-02 07:58:06 UTC  CROP  P09 P09_c01.jpg scan_box=1457,418,1633,506 size=700x350
2026-12-02 07:58:06 UTC  CROP  P10 P10_c01.jpg scan_box=841,510,943,591 size=700x556
2026-12-02 07:58:07 UTC  CROP  P11 P11_c01.jpg scan_box=700,700,1138,780 size=700x128
2026-12-02 07:58:07 UTC  CROP  P12 P12_c01.jpg scan_box=1336,689,1502,775 size=700x363
2026-12-02 07:58:07 UTC  CROP  P13 P13_c01.jpg scan_box=1499,697,1631,774 size=700x408
2026-12-02 07:58:07 UTC  CROP  P14 P14_c01.jpg scan_box=350,807,505,877 size=700x316
2026-12-02 07:58:07 UTC  CROP  P15 P15_c01.jpg scan_box=947,807,1064,895 size=700x526
2026-12-02 07:58:07 UTC  CROP  P16 P16_c01.jpg scan_box=1311,886,1448,981 size=700x485
2026-12-02 07:58:07 UTC  CROP  P17 P17_c01.jpg scan_box=276,982,348,1078 size=525x700 on=G02
2026-12-02 07:58:08 UTC  CROP  P18 P18_c01.jpg scan_box=1029,1193,1381,1278 size=700x169 on=G04
2026-12-02 07:58:08 UTC  CROP  P19 P19_c01.jpg scan_box=15,993,315,1545 size=380x700 on=page.jpg
2026-12-02 07:58:08 UTC  CROP  P22 P22_c01.jpg scan_box=11,570,315,1074 size=422x700 on=page.jpg
2026-12-02 07:58:08 UTC  CROP  P20 P20_c01.jpg scan_box=1505,1417,1591,1487 size=700x570
2026-12-02 07:58:08 UTC  CROP  P21 P21_c01.jpg scan_box=1552,1509,1634,1594 size=675x700
2026-12-02 07:59:42 UTC  READINGS  places=20 letters=38 seen_sha256=67f321a6aaa23648b717ca3a183dffe1e2684f13604622919846831c86449310
2026-12-02 08:01:00 UTC  CROP  P19 P19_c02.jpg scan_box=235,610,295,902 size=144x700 on=page.jpg
2026-12-02 08:02:47 UTC  APPLY  places=20 changed=6 page_sha256=a5ddb0be8e6ac067152dfea2a660a08ecbc5d9953df8952150378188e34a8257 answers_sha256=6e58d190963872e941bbd1c996572b9aaa8dbd67ed367e6517af7669f88b1ad2 unknown_commands=0
2026-12-02 08:02:47 UTC  DONE  all conditions hold
2026-12-02 08:11:56 UTC  APPLY  places=20 changed=6 page_sha256=a5ddb0be8e6ac067152dfea2a660a08ecbc5d9953df8952150378188e34a8257 answers_sha256=f8b03895f7465b270791bdff8acef06cee0d56979a503c5b6ca403316f9a9d51 unknown_commands=0
2026-12-02 08:11:56 UTC  DONE  all conditions hold
2026-12-02 08:12:48 UTC  DONE  all conditions hold
```
