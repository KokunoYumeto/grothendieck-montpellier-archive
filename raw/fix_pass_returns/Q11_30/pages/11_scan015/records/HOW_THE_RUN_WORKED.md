# How the run worked: Q11_30_11_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_30_11_015

Page: cote 11, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 09:28:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:43:29 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=16
2026-12-02 08:44:42 UTC  CROP  P01 P01_c01.jpg scan_box=1506,161,1671,254 size=700x395
2026-12-02 08:44:42 UTC  CROP  P03 P03_c01.jpg scan_box=34,520,204,866 size=344x700 on=G02
2026-12-02 08:44:42 UTC  CROP  P04 P04_c01.jpg scan_box=997,571,1290,773 size=700x483
2026-12-02 08:44:42 UTC  CROP  P04 P04_c02.jpg scan_box=851,801,1243,890 size=700x159
2026-12-02 08:44:43 UTC  CROP  P05 P05_c01.jpg scan_box=316,925,563,1065 size=700x397
2026-12-02 08:44:43 UTC  CROP  P06 P06_c01.jpg scan_box=687,1071,861,1159 size=700x354
2026-12-02 08:44:43 UTC  CROP  P08 P08_c01.jpg scan_box=637,1289,786,1387 size=700x460
2026-12-02 08:44:43 UTC  CROP  P10 P10_c01.jpg scan_box=1183,1368,1680,1467 size=700x139
2026-12-02 08:44:43 UTC  CROP  P11 P11_c01.jpg scan_box=923,1489,1140,1588 size=700x319
2026-12-02 08:44:43 UTC  CROP  P13 P13_c01.jpg scan_box=443,1705,673,1803 size=700x298
2026-12-02 08:44:44 UTC  CROP  P14 P14_c01.jpg scan_box=852,1917,1018,1986 size=700x291
2026-12-02 08:44:44 UTC  CROP  P15 P15_c01.jpg scan_box=665,1971,922,2072 size=700x275
2026-12-02 08:44:44 UTC  CROP  P15 P15_c02.jpg scan_box=932,1978,1080,2067 size=700x421
2026-12-02 08:44:44 UTC  CROP  P16 P16_c01.jpg scan_box=560,2131,782,2200 size=700x218
2026-12-02 08:44:44 UTC  CROP  P16 P16_c02.jpg scan_box=1077,2133,1466,2197 size=700x115
2026-12-02 08:44:44 UTC  CROP  P17 P17_c01.jpg scan_box=47,1999,377,2205 size=700x437 on=G05
2026-12-02 08:45:59 UTC  READINGS  places=13 letters=23 seen_sha256=70337cf567b96b0797c6c9e300190d626130bfd1299ea8d51871cef624bd8c68
2026-12-02 08:47:17 UTC  CROP  P13 P13_c02.jpg scan_box=745,1590,1214,1679 size=700x133 on=G04
2026-12-02 08:49:34 UTC  APPLY  places=13 changed=9 page_sha256=193060b08e93131cdc3b5ed33fd2e37505e765f0b074680484f2fc1674c0bc7f answers_sha256=31097b84324226ed158174af607ae3d1223dd16e189a7e31e26528a252d536bf unknown_commands=0
2026-12-02 08:49:34 UTC  DONE  all conditions hold
2026-12-02 09:28:00 UTC  DONE  all conditions hold
```
