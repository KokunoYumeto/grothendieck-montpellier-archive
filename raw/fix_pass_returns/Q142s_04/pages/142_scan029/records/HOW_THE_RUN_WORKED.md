# How the run worked: Q142s_04_142_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_04_142_029

Page: cote 142, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 15:56:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:50:08 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=31
2026-12-02 15:51:30 UTC  CROP  P01 P01_c01.jpg scan_box=406,86,710,170 size=700x193
2026-12-02 15:51:30 UTC  CROP  P02 P02_c01.jpg scan_box=1254,88,1442,180 size=700x343
2026-12-02 15:51:30 UTC  CROP  P03 P03_c01.jpg scan_box=442,176,738,263 size=700x206
2026-12-02 15:51:30 UTC  CROP  P04 P04_c01.jpg scan_box=1133,166,1264,263 size=700x518
2026-12-02 15:51:31 UTC  CROP  P05 P05_c01.jpg scan_box=1379,168,1536,265 size=700x432
2026-12-02 15:51:31 UTC  CROP  P06 P06_c01.jpg scan_box=448,254,561,344 size=700x558
2026-12-02 15:51:31 UTC  CROP  P07 P07_c01.jpg scan_box=953,268,1047,343 size=700x559
2026-12-02 15:51:31 UTC  CROP  P08 P08_c01.jpg scan_box=285,387,449,464 size=700x329
2026-12-02 15:51:31 UTC  CROP  P09 P09_c01.jpg scan_box=921,339,1024,417 size=700x530
2026-12-02 15:51:31 UTC  CROP  P10 P10_c01.jpg scan_box=1056,368,1197,428 size=700x298
2026-12-02 15:51:31 UTC  CROP  P11 P11_c01.jpg scan_box=797,486,909,583 size=700x606
2026-12-02 15:51:32 UTC  CROP  P12 P12_c01.jpg scan_box=1183,623,1456,723 size=700x256
2026-12-02 15:51:32 UTC  CROP  P13 P13_c01.jpg scan_box=356,695,1005,804 size=700x118
2026-12-02 15:51:32 UTC  CROP  P13 P13_c02.jpg scan_box=1328,663,1659,774 size=700x235
2026-12-02 15:51:32 UTC  CROP  P20 P20_c01.jpg scan_box=1439,1299,1550,1387 size=700x555
2026-12-02 15:51:32 UTC  CROP  P21 P21_c01.jpg scan_box=505,1427,727,1510 size=700x262
2026-12-02 15:51:32 UTC  CROP  P23 P23_c01.jpg scan_box=266,1488,755,1599 size=700x159
2026-12-02 15:51:32 UTC  CROP  P28 P28_c01.jpg scan_box=498,1719,587,1782 size=700x496
2026-12-02 15:51:33 UTC  CROP  P32 P32_c01.jpg scan_box=23,23,459,558 size=570x700
2026-12-02 15:51:33 UTC  CROP  P32 P32_c02.jpg scan_box=15,450,367,997 size=450x700
2026-12-02 15:51:33 UTC  CROP  P33 P33_c01.jpg scan_box=1160,809,1659,1276 size=700x655
2026-12-02 15:52:29 UTC  CROP  P28 P28_c02.jpg scan_box=399,1710,464,1773 size=700x678
2026-12-02 15:53:50 UTC  READINGS  places=20 letters=32 seen_sha256=434e5d957fd52aee8ad46598cce45a17ab764da53b7cbcf12af7e0889862eb3b
2026-12-02 15:55:25 UTC  CROP  P03 P03_c02.jpg scan_box=213,142,520,288 size=700x333
2026-12-02 15:56:53 UTC  APPLY  places=20 changed=5 page_sha256=812b0132573c02dd6be479bdae30d56dc5ba1b3e1916d8d5e3a9e4f7d6ce5693 answers_sha256=c12d7902dfb2d282455be21ee64a1afe38b032d3505bf660c66a2228781281a3 unknown_commands=0
2026-12-02 15:56:54 UTC  DONE  all conditions hold
```
