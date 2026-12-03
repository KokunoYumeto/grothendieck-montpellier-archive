# How the run worked: Q156x8_05_156-8_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_05_156-8_029

Page: cote 156-8, scan 29. Written by tools/done.py from out/progress.log, 2026-12-03 12:31:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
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
2026-12-03 12:15:29 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=19
2026-12-03 12:16:23 UTC  CROP  P01 P01_c01.jpg scan_box=991,187,1216,257 size=700x218
2026-12-03 12:16:23 UTC  CROP  P02 P02_c01.jpg scan_box=529,261,999,328 size=700x100
2026-12-03 12:16:23 UTC  CROP  P03 P03_c01.jpg scan_box=591,326,879,400 size=700x180
2026-12-03 12:16:23 UTC  CROP  P07 P07_c01.jpg scan_box=1005,684,1233,759 size=700x230
2026-12-03 12:16:23 UTC  CROP  P07 P07_c02.jpg scan_box=1369,687,1587,774 size=700x279
2026-12-03 12:16:24 UTC  CROP  P08 P08_c01.jpg scan_box=613,871,699,940 size=700x562
2026-12-03 12:16:24 UTC  CROP  P10 P10_c01.jpg scan_box=1262,854,1340,919 size=700x583
2026-12-03 12:16:24 UTC  CROP  P11 P11_c01.jpg scan_box=880,931,975,1025 size=700x693
2026-12-03 12:16:24 UTC  CROP  P12 P12_c01.jpg scan_box=295,1505,578,1594 size=700x220
2026-12-03 12:16:24 UTC  CROP  P13 P13_c01.jpg scan_box=833,1648,920,1742 size=648x700
2026-12-03 12:16:24 UTC  CROP  P14 P14_c01.jpg scan_box=919,1649,1010,1747 size=650x700
2026-12-03 12:16:24 UTC  CROP  P15 P15_c01.jpg scan_box=246,1869,339,1948 size=700x595
2026-12-03 12:16:25 UTC  CROP  P15 P15_c02.jpg scan_box=746,1826,882,1927 size=700x520
2026-12-03 12:16:25 UTC  CROP  P15 P15_c03.jpg scan_box=929,1812,1261,1914 size=700x215
2026-12-03 12:16:25 UTC  CROP  P16 P16_c01.jpg scan_box=1409,1879,1634,1977 size=700x305
2026-12-03 12:16:25 UTC  CROP  P17 P17_c01.jpg scan_box=815,2005,1061,2139 size=700x381
2026-12-03 12:16:25 UTC  CROP  P17 P17_c02.jpg scan_box=1064,2051,1145,2135 size=675x700
2026-12-03 12:16:25 UTC  CROP  P18 P18_c01.jpg scan_box=335,2158,561,2230 size=700x223
2026-12-03 12:16:25 UTC  CROP  P19 P19_c01.jpg scan_box=705,2213,849,2271 size=700x282
2026-12-03 12:18:09 UTC  READINGS  places=15 letters=29 seen_sha256=fa96897de038a0a01233e3182ce24d0a4aeb0b065d8c2e0f3af7aa9c67df8ffd
2026-12-03 12:20:16 UTC  CROP  P11 P11_c02.jpg scan_box=985,942,1059,994 size=700x492
2026-12-03 12:21:47 UTC  APPLY  places=15 changed=8 page_sha256=ad1ee5738355bb653db72588d3f7c5155db8217006f7798b7df5f0189e90c938 answers_sha256=0219499e853b30cf3bb5324f78edd41756be34ef00e02d3291dca7d9c0fbea6c unknown_commands=0
2026-12-03 12:21:47 UTC  DONE  all conditions hold
2026-12-03 12:31:16 UTC  DONE  all conditions hold
```
