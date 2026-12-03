# How the run worked: Q157x5_40_157-5_203

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_40_157-5_203

Page: cote 157-5, scan 203. Written by tools/done.py from out/progress.log, 2026-12-03 16:16:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:00:14 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=21
2026-12-03 16:01:35 UTC  CROP  P04 P04_c01.jpg scan_box=1281,420,1406,528 size=700x605
2026-12-03 16:01:35 UTC  CROP  P06 P06_c01.jpg scan_box=1286,912,1638,1034 size=700x243
2026-12-03 16:01:35 UTC  CROP  P07 P07_c01.jpg scan_box=1200,1077,1345,1179 size=700x492
2026-12-03 16:01:35 UTC  CROP  P08 P08_c01.jpg scan_box=198,1189,861,1328 size=700x147
2026-12-03 16:01:35 UTC  CROP  P10 P10_c01.jpg scan_box=205,1540,482,1685 size=700x366
2026-12-03 16:01:36 UTC  CROP  P11 P11_c01.jpg scan_box=1052,1588,1665,1744 size=700x178
2026-12-03 16:01:36 UTC  CROP  P12 P12_c01.jpg scan_box=460,1748,583,1826 size=700x444
2026-12-03 16:01:36 UTC  CROP  P15 P15_c01.jpg scan_box=1391,1879,1591,1974 size=700x332
2026-12-03 16:01:36 UTC  CROP  P17 P17_c01.jpg scan_box=712,2142,852,2252 size=700x550
2026-12-03 16:01:36 UTC  CROP  P19 P19_c01.jpg scan_box=247,2247,488,2350 size=700x299
2026-12-03 16:03:14 UTC  CROP  X01 X01_c01.jpg scan_box=20,689,511,1104 size=700x592 on=G02
2026-12-03 16:03:14 UTC  CROP  X02 X02_c01.jpg scan_box=5,1594,408,2023 size=658x700 on=G05
2026-12-03 16:04:34 UTC  READINGS  places=10 letters=10 seen_sha256=8909283e7e5dab2e0b3905277132be26e2350db3325e4f75e082aa0367e744eb
2026-12-03 16:06:42 UTC  CROP  X03 X03_c01.jpg scan_box=1005,1543,1660,1669 size=700x135 on=G04
2026-12-03 16:07:43 UTC  APPLY  places=10 changed=12 page_sha256=b05a91166fbcfa24b501ccc548c0300b4650068eb9d9214fb92cbcb64c722fb8 answers_sha256=acbf8f42d6ad9b3ada62703a9eb02ba43c9110008a967197b26c3e167df310dd unknown_commands=0
2026-12-03 16:07:43 UTC  DONE  all conditions hold
2026-12-03 16:16:18 UTC  DONE  all conditions hold
```
