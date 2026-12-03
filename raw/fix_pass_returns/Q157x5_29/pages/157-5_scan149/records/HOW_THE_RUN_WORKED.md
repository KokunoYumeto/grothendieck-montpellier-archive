# How the run worked: Q157x5_29_157-5_149

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_29_157-5_149

Page: cote 157-5, scan 149. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:10 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=21
2026-12-03 15:54:56 UTC  CROP  P01 P01_c01.jpg scan_box=214,94,343,166 size=700x391
2026-12-03 15:54:56 UTC  CROP  P02 P02_c01.jpg scan_box=1444,149,1669,230 size=700x252
2026-12-03 15:54:56 UTC  CROP  P03 P03_c01.jpg scan_box=526,344,837,424 size=700x180
2026-12-03 15:54:56 UTC  CROP  P04 P04_c01.jpg scan_box=866,698,1113,889 size=700x541
2026-12-03 15:54:57 UTC  CROP  P04 P04_c02.jpg scan_box=525,835,970,948 size=700x178
2026-12-03 15:54:57 UTC  CROP  P06 P06_c01.jpg scan_box=961,875,1540,975 size=700x121
2026-12-03 15:54:57 UTC  CROP  P07 P07_c01.jpg scan_box=1469,994,1669,1108 size=700x399
2026-12-03 15:54:57 UTC  CROP  P08 P08_c01.jpg scan_box=1094,1152,1274,1256 size=700x404
2026-12-03 15:54:57 UTC  CROP  P10 P10_c01.jpg scan_box=917,1408,1421,1511 size=700x143
2026-12-03 15:54:58 UTC  CROP  P13 P13_c01.jpg scan_box=812,1763,1062,1861 size=700x274
2026-12-03 15:54:58 UTC  CROP  P14 P14_c01.jpg scan_box=1388,1831,1534,1923 size=700x441
2026-12-03 15:54:58 UTC  CROP  P17 P17_c01.jpg scan_box=658,1916,1313,2026 size=700x118
2026-12-03 15:54:58 UTC  CROP  P18 P18_c01.jpg scan_box=682,1968,1001,2110 size=700x312
2026-12-03 15:54:58 UTC  CROP  P18 P18_c02.jpg scan_box=974,1956,1426,2087 size=700x203
2026-12-03 15:54:59 UTC  CROP  P20 P20_c01.jpg scan_box=558,2107,678,2180 size=700x426
2026-12-03 15:54:59 UTC  CROP  P21 P21_c01.jpg scan_box=528,2147,864,2312 size=700x344
2026-12-03 15:54:59 UTC  CROP  P21 P21_c02.jpg scan_box=1050,2079,1306,2192 size=700x309
2026-12-03 15:57:37 UTC  READINGS  places=14 letters=14 seen_sha256=e9aa765361fc3e5391a33c571dd30f54115910a8ac42f9f33e2b2be2c919bb5b
2026-12-03 16:04:29 UTC  APPLY  places=14 changed=11 page_sha256=41601979c6db95285afd95775c77ace658b6e155a12e5107bf9da7fca56446b7 answers_sha256=8311d3a6c8fd8bb95120a9a7f3569931d5d500dd0d47f80fbbfc5f33e097e01c unknown_commands=0
2026-12-03 16:04:29 UTC  DONE  all conditions hold
2026-12-03 16:04:57 UTC  DONE  all conditions hold
```
