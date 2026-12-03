# How the run worked: Q57_17_57_217

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_17_57_217

Page: cote 57, scan 217. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:27 UTC.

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
| a letter | 7 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:08:35 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=24
2026-12-03 15:09:38 UTC  CROP  P01 P01_c01.jpg scan_box=590,71,919,143 size=700x153
2026-12-03 15:09:38 UTC  CROP  P02 P02_c01.jpg scan_box=1051,158,1207,231 size=700x328
2026-12-03 15:09:38 UTC  CROP  P03 P03_c01.jpg scan_box=481,235,660,312 size=700x301
2026-12-03 15:09:38 UTC  CROP  P03 P03_c02.jpg scan_box=682,233,860,316 size=700x326
2026-12-03 15:09:39 UTC  CROP  X01 X01_c01.jpg scan_box=451,339,596,416 size=700x372 on=G01
2026-12-03 15:09:39 UTC  CROP  P12 P12_c01.jpg scan_box=1644,648,1723,725 size=700x682
2026-12-03 15:09:39 UTC  CROP  P13 P13_c01.jpg scan_box=359,718,654,803 size=700x202
2026-12-03 15:09:39 UTC  CROP  P14 P14_c01.jpg scan_box=1090,709,1453,823 size=700x220
2026-12-03 15:09:40 UTC  CROP  P16 P16_c01.jpg scan_box=1516,945,1603,1032 size=700x700
2026-12-03 15:09:40 UTC  CROP  P18 P18_c01.jpg scan_box=527,1433,1178,1522 size=700x96
2026-12-03 15:09:40 UTC  CROP  P19 P19_c01.jpg scan_box=802,1565,862,1628 size=667x700
2026-12-03 15:09:40 UTC  CROP  P21 P21_c01.jpg scan_box=927,1634,1058,1744 size=700x588
2026-12-03 15:09:40 UTC  CROP  P22 P22_c01.jpg scan_box=1322,1678,1475,1751 size=700x334
2026-12-03 15:09:41 UTC  CROP  P23 P23_c01.jpg scan_box=375,1773,466,1861 size=700x677
2026-12-03 15:09:41 UTC  CROP  P24 P24_c01.jpg scan_box=978,1928,1116,2009 size=700x411
2026-12-03 15:09:41 UTC  CROP  P24 P24_c02.jpg scan_box=712,2027,1078,2139 size=700x214
2026-12-03 15:09:41 UTC  CROP  P24 P24_c03.jpg scan_box=1134,2026,1224,2110 size=700x653
2026-12-03 15:10:31 UTC  READINGS  places=14 letters=26 seen_sha256=3108eb09810976116d0566db93881a64436c38a80166a635926f6a960302888f
2026-12-03 15:12:15 UTC  APPLY  places=14 changed=7 page_sha256=655eceee6e2b1db4cdf8aff1bc36ce60359b29be76b255abbcd439d2283a9468 answers_sha256=5e8cd4e214d5a2af2d4cc8a43a403c5f1f29ed8a1313a8843c554abf0c6b8115 unknown_commands=0
2026-12-03 15:12:15 UTC  DONE  all conditions hold
2026-12-03 15:22:27 UTC  DONE  all conditions hold
```
