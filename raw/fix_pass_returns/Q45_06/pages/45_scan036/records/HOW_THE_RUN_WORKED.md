# How the run worked: Q45_06_45_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_06_45_036

Page: cote 45, scan 36. Written by tools/done.py from out/progress.log, 2026-12-03 15:50:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:16 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=15
2026-12-03 15:47:08 UTC  CROP  P03 P03_c01.jpg scan_box=510,349,1103,455 size=700x125
2026-12-03 15:47:09 UTC  CROP  P04 P04_c01.jpg scan_box=700,794,1139,852 size=700x92
2026-12-03 15:47:09 UTC  CROP  P04 P04_c02.jpg scan_box=1168,779,1547,870 size=700x168
2026-12-03 15:47:09 UTC  CROP  P05 P05_c01.jpg scan_box=454,960,563,1012 size=700x334
2026-12-03 15:47:10 UTC  CROP  P09 P09_c01.jpg scan_box=1127,1039,1525,1110 size=700x125
2026-12-03 15:47:10 UTC  CROP  P11 P11_c01.jpg scan_box=538,1249,895,1341 size=700x180
2026-12-03 15:47:10 UTC  CROP  P12 P12_c01.jpg scan_box=491,1475,628,1566 size=700x465
2026-12-03 15:47:11 UTC  CROP  P13 P13_c01.jpg scan_box=625,1755,927,1872 size=700x271
2026-12-03 15:47:11 UTC  CROP  P13 P13_c02.jpg scan_box=965,1764,1500,1879 size=700x150
2026-12-03 15:47:11 UTC  CROP  P14 P14_c01.jpg scan_box=550,1955,620,2021 size=700x660
2026-12-03 15:47:12 UTC  CROP  P15 P15_c01.jpg scan_box=814,1893,1099,2015 size=700x300
2026-12-03 15:47:12 UTC  CROP  P16 P16_c01.jpg scan_box=0,304,92,441 size=470x700
2026-12-03 15:48:23 UTC  CROP  P13 P13_c03.jpg scan_box=812,1782,895,1851 size=700x582
2026-12-03 15:49:04 UTC  READINGS  places=10 letters=18 seen_sha256=8232c79ff193d8d79d8722ec747fab3793d1e2f29e044f08ae7c57e89e18db4c
2026-12-03 15:50:04 UTC  CROP  X01 X01_c01.jpg scan_box=1339,1276,1561,1352 size=700x240 on=G02
2026-12-03 15:50:52 UTC  APPLY  places=10 changed=4 page_sha256=c7085c3a5916c7c62923e270bb026a4c6f2ce3e90c1638a4bed4a7df78e19405 answers_sha256=368d34f6398db6b05dfc3f4ff955b28f7eecdc57f57de0a8979397399409f923 unknown_commands=0
2026-12-03 15:50:52 UTC  DONE  all conditions hold
```
