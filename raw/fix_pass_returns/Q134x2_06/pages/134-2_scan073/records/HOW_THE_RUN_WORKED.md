# How the run worked: Q134x2_06_134-2_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_06_134-2_073

Page: cote 134-2, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 13:45:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 4 |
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
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:33:42 UTC  PLACES  places=13 pictures=7 his=0 placed_by_map=27
2026-12-02 13:34:51 UTC  CROP  P01 P01_c01.jpg scan_box=780,120,932,196 size=700x350 on=page.jpg
2026-12-02 13:34:51 UTC  CROP  P07 P07_c01.jpg scan_box=853,409,909,461 size=700x650
2026-12-02 13:34:52 UTC  CROP  P10 P10_c01.jpg scan_box=1356,404,1416,478 size=568x700
2026-12-02 13:34:52 UTC  CROP  P11 P11_c01.jpg scan_box=725,661,862,725 size=700x327
2026-12-02 13:34:52 UTC  CROP  P11 P11_c02.jpg scan_box=694,758,764,814 size=700x560
2026-12-02 13:34:52 UTC  CROP  P14 P14_c01.jpg scan_box=722,1112,783,1180 size=628x700
2026-12-02 13:34:52 UTC  CROP  P14 P14_c02.jpg scan_box=684,1206,765,1272 size=700x570
2026-12-02 13:34:52 UTC  CROP  P19 P19_c01.jpg scan_box=1258,1399,1576,1483 size=700x185
2026-12-02 13:34:52 UTC  CROP  P20 P20_c01.jpg scan_box=844,1498,945,1549 size=700x353
2026-12-02 13:34:53 UTC  CROP  P22 P22_c01.jpg scan_box=991,1755,1069,1817 size=700x556
2026-12-02 13:34:53 UTC  CROP  P23 P23_c01.jpg scan_box=1031,1733,1137,1814 size=700x535
2026-12-02 13:34:53 UTC  CROP  P24 P24_c01.jpg scan_box=230,1812,477,1909 size=700x275
2026-12-02 13:34:53 UTC  CROP  P28 P28_c01.jpg scan_box=28,1652,372,2124 size=510x700 on=page.jpg
2026-12-02 13:36:28 UTC  READINGS  places=13 letters=25 seen_sha256=62480ca3981da40e613aa87556946a67b30204a17daf66e4ec70a45a4dd0e549
2026-12-02 13:38:58 UTC  CROP  X01 X01_c01.jpg scan_box=628,1401,946,1485 size=700x185 on=G05
2026-12-02 13:38:59 UTC  CROP  P11 P11_c03.jpg scan_box=1133,1893,1208,1944 size=700x476 on=G06
2026-12-02 13:38:59 UTC  CROP  P14 P14_c03.jpg scan_box=416,1954,473,2014 size=665x700 on=G06
2026-12-02 13:39:56 UTC  CROP  X02 X02_c01.jpg scan_box=878,1428,949,1484 size=700x552 on=G05
2026-12-02 13:42:51 UTC  APPLY  places=13 changed=8 page_sha256=73d813cf96f8e35671cb46247d98ace88bf3aa80397beaca82f86c4a93f73cc1 answers_sha256=036286066310a08c6fec25780e59e25c1a30eee039037307e5e731423c743bb6 unknown_commands=0
2026-12-02 13:42:51 UTC  DONE  all conditions hold
2026-12-02 13:45:18 UTC  DONE  all conditions hold
```
