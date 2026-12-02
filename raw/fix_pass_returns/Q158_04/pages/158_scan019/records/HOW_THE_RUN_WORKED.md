# How the run worked: Q158_04_158_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_04_158_019

Page: cote 158, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:24:08 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=16
2026-12-02 12:25:32 UTC  CROP  P01 P01_c01.jpg scan_box=229,135,530,217 size=700x191
2026-12-02 12:25:33 UTC  CROP  P02 P02_c01.jpg scan_box=235,285,632,464 size=700x316
2026-12-02 12:25:34 UTC  CROP  P02 P02_c02.jpg scan_box=940,304,1541,606 size=700x352
2026-12-02 12:25:34 UTC  CROP  P03 P03_c01.jpg scan_box=359,508,527,664 size=700x650
2026-12-02 12:25:35 UTC  CROP  P04 P04_c01.jpg scan_box=1104,678,1563,794 size=700x177 on=G02
2026-12-02 12:25:36 UTC  CROP  P05 P05_c01.jpg scan_box=237,738,609,1006 size=700x504
2026-12-02 12:25:36 UTC  CROP  P06 P06_c01.jpg scan_box=846,771,1142,986 size=700x508
2026-12-02 12:25:37 UTC  CROP  P07 P07_c01.jpg scan_box=562,1024,674,1207 size=428x700
2026-12-02 12:25:38 UTC  CROP  P08 P08_c01.jpg scan_box=759,1008,972,1230 size=672x700
2026-12-02 12:25:39 UTC  CROP  P09 P09_c01.jpg scan_box=1161,928,1529,1236 size=700x586
2026-12-02 12:25:39 UTC  CROP  P10 P10_c01.jpg scan_box=283,1246,706,1393 size=700x243
2026-12-02 12:25:40 UTC  CROP  P11 P11_c01.jpg scan_box=1026,1240,1319,1394 size=700x368
2026-12-02 12:25:41 UTC  CROP  P13 P13_c01.jpg scan_box=1409,1566,1642,1630 size=700x192
2026-12-02 12:25:41 UTC  CROP  P14 P14_c01.jpg scan_box=193,1861,785,1975 size=700x135
2026-12-02 12:25:42 UTC  CROP  P15 P15_c01.jpg scan_box=764,1676,1043,1915 size=700x600
2026-12-02 12:25:42 UTC  CROP  P16 P16_c01.jpg scan_box=1332,1799,1511,1997 size=633x700
2026-12-02 12:27:49 UTC  READINGS  places=15 letters=30 seen_sha256=14aca56e4f19f4dae3bf2f1f4d9de0d0aceb1adc192ca716a4fad1b1004cfa29
2026-12-02 12:29:44 UTC  CROP  P01 P01_c02.jpg scan_box=784,124,923,212 size=700x443
2026-12-02 12:29:45 UTC  CROP  P03 P03_c02.jpg scan_box=1447,306,1545,432 size=544x700
2026-12-02 12:29:46 UTC  CROP  P05 P05_c02.jpg scan_box=521,796,599,890 size=581x700
2026-12-02 12:29:46 UTC  CROP  P05 P05_c03.jpg scan_box=400,932,482,1006 size=700x632
2026-12-02 12:29:47 UTC  CROP  P11 P11_c02.jpg scan_box=1411,1263,1531,1362 size=700x578
2026-12-02 12:33:55 UTC  APPLY  places=15 changed=7 page_sha256=b5d84c8698359268425427e5774eab3ab0199a762d5288f75eb8a6efba3f5575 answers_sha256=69fed42158783e6bd904c23ae43ed990837ca63b641a80517b7623542a56b191 unknown_commands=0
2026-12-02 12:33:55 UTC  DONE  all conditions hold
2026-12-02 13:01:24 UTC  DONE  all conditions hold
```
