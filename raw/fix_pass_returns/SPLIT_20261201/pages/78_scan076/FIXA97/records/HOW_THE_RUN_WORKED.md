# How the run worked: FIXA97_78_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA97_78_076

Page: cote 78, scan 76. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:12:51 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=19
2026-12-01 15:13:10 UTC  CROP  P01 P01_c01.jpg scan_box=235,70,504,135 size=700x169
2026-12-01 15:13:11 UTC  CROP  P03 P03_c01.jpg scan_box=661,167,844,247 size=700x306
2026-12-01 15:13:12 UTC  CROP  P03 P03_c02.jpg scan_box=1028,169,1319,246 size=700x185
2026-12-01 15:13:13 UTC  CROP  P04 P04_c01.jpg scan_box=604,257,768,351 size=700x401
2026-12-01 15:13:13 UTC  CROP  P05 P05_c01.jpg scan_box=898,236,1234,311 size=700x156
2026-12-01 15:13:14 UTC  CROP  P06 P06_c01.jpg scan_box=532,392,718,492 size=700x376
2026-12-01 15:13:15 UTC  CROP  P07 P07_c01.jpg scan_box=977,403,1144,471 size=700x285
2026-12-01 15:13:15 UTC  CROP  P08 P08_c01.jpg scan_box=1188,385,1354,477 size=700x388
2026-12-01 15:13:16 UTC  CROP  P09 P09_c01.jpg scan_box=352,519,516,613 size=700x401
2026-12-01 15:13:17 UTC  CROP  P10 P10_c01.jpg scan_box=636,539,709,595 size=700x537
2026-12-01 15:13:17 UTC  CROP  P11 P11_c01.jpg scan_box=734,464,901,553 size=700x373
2026-12-01 15:13:19 UTC  CROP  P12 P12_c01.jpg scan_box=1515,522,1602,593 size=700x571
2026-12-01 15:13:20 UTC  CROP  P13 P13_c01.jpg scan_box=241,655,402,740 size=700x370
2026-12-01 15:13:21 UTC  CROP  P14 P14_c01.jpg scan_box=726,748,908,847 size=700x381
2026-12-01 15:13:22 UTC  CROP  P17 P17_c01.jpg scan_box=771,1011,943,1116 size=700x427
2026-12-01 15:13:22 UTC  CROP  P19 P19_c01.jpg scan_box=1405,1398,1556,1498 size=700x464
2026-12-01 15:13:23 UTC  CROP  P20 P20_c01.jpg scan_box=1266,1521,1615,1596 size=700x150
2026-12-01 15:13:24 UTC  CROP  P26 P26_c01.jpg scan_box=326,2220,495,2316 size=700x398
2026-12-01 15:13:25 UTC  CROP  P27 P27_c01.jpg scan_box=1064,2211,1244,2307 size=700x373
2026-12-01 15:13:50 UTC  READINGS  places=19 letters=27 seen_sha256=b6cd6787c615d0ce4111e19e6539d48a3080c321a9a71ae30103322a5d93e522
2026-12-01 15:14:07 UTC  CROP  P23 P23_c01.jpg scan_box=628,1720,931,1800 size=700x185
2026-12-01 15:14:10 UTC  CROP  P05 P05_c02.jpg scan_box=1040,237,1206,296 size=700x249
2026-12-01 15:15:37 UTC  APPLY  places=19 changed=3 page_sha256=4435563db6cca2dc9846c1828f86a0a4bef4f5d7acc0c792e95413558da8d04e answers_sha256=a5c0165bcfcf94c8396251d4b91d450c06385cc3840a0d5c2ca2af1f2d1dbd48 unknown_commands=0
2026-12-01 15:15:46 UTC  DONE  all conditions hold
2026-12-01 15:43:48 UTC  DONE  all conditions hold
```
