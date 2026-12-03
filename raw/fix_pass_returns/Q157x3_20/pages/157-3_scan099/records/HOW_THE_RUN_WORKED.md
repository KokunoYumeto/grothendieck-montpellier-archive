# How the run worked: Q157x3_20_157-3_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_20_157-3_099

Page: cote 157-3, scan 99. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P39 (none (M01 x1.00)).

## The log

```
2026-12-03 15:37:10 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=38
2026-12-03 15:38:59 UTC  CROP  P02 P02_c01.jpg scan_box=714,172,1076,229 size=700x110
2026-12-03 15:38:59 UTC  CROP  P10 P10_c01.jpg scan_box=1318,631,1416,708 size=700x550
2026-12-03 15:39:00 UTC  CROP  P11 P11_c01.jpg scan_box=840,734,922,812 size=700x666
2026-12-03 15:39:00 UTC  CROP  P12 P12_c01.jpg scan_box=1388,681,1499,745 size=700x404
2026-12-03 15:39:01 UTC  CROP  P13 P13_c01.jpg scan_box=240,877,397,967 size=700x401
2026-12-03 15:39:01 UTC  CROP  P15 P15_c01.jpg scan_box=1199,783,1392,870 size=700x316
2026-12-03 15:39:01 UTC  CROP  P22 P22_c01.jpg scan_box=819,1301,1085,1393 size=700x242
2026-12-03 15:39:02 UTC  CROP  P23 P23_c01.jpg scan_box=502,1448,635,1588 size=665x700
2026-12-03 15:39:02 UTC  CROP  P25 P25_c01.jpg scan_box=1388,1381,1635,1487 size=700x300
2026-12-03 15:39:03 UTC  CROP  P27 P27_c01.jpg scan_box=622,1812,847,1908 size=700x299
2026-12-03 15:39:03 UTC  CROP  P28 P28_c01.jpg scan_box=1219,1744,1497,1846 size=700x257
2026-12-03 15:39:04 UTC  CROP  P30 P30_c01.jpg scan_box=1350,1835,1513,1912 size=700x331
2026-12-03 15:39:04 UTC  CROP  P32 P32_c01.jpg scan_box=698,1952,1005,2031 size=700x180
2026-12-03 15:39:04 UTC  CROP  P33 P33_c01.jpg scan_box=1241,1890,1461,1984 size=700x299
2026-12-03 15:39:04 UTC  CROP  P34 P34_c01.jpg scan_box=557,1994,1110,2088 size=700x119
2026-12-03 15:39:05 UTC  CROP  P37 P37_c01.jpg scan_box=283,2188,396,2256 size=700x421 on=G04
2026-12-03 15:39:05 UTC  CROP  P42 P42_c01.jpg scan_box=18,1894,330,2258 size=600x700
2026-12-03 15:40:57 UTC  READINGS  places=18 letters=18 seen_sha256=67462014335c87df5eead80e6a5a525f8446a98b02c61032abebffeaacebccc2
2026-12-03 15:43:17 UTC  CROP  P11 P11_c02.jpg scan_box=914,720,1085,800 size=700x327
2026-12-03 15:43:17 UTC  CROP  P42 P42_c02.jpg scan_box=18,2113,103,2257 size=413x700
2026-12-03 15:43:18 UTC  CROP  P41 P41_c01.jpg scan_box=250,1579,391,1727 size=667x700
2026-12-03 15:45:47 UTC  APPLY  places=18 changed=14 page_sha256=a2e1e1a88808e28ea27e9cd9c446a62c2ae0b5c958775b053615fe9bd0a9b7a4 answers_sha256=a514c35d743830a4aa1e32ca6c8ea1cac83ff91b76b7e56119eaa43310a49787 unknown_commands=0
2026-12-03 15:45:47 UTC  DONE  all conditions hold
2026-12-03 15:55:11 UTC  DONE  all conditions hold
```
