# How the run worked: Q157x4_67_157-4_335

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_67_157-4_335

Page: cote 157-4, scan 335. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:01 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=22
2026-12-03 15:29:54 UTC  CROP  P01 P01_c01.jpg scan_box=1063,92,1338,200 size=700x275
2026-12-03 15:29:55 UTC  CROP  P06 P06_c01.jpg scan_box=326,543,415,632 size=700x700
2026-12-03 15:29:55 UTC  CROP  P07 P07_c01.jpg scan_box=1128,469,1672,571 size=700x131
2026-12-03 15:29:55 UTC  CROP  P08 P08_c01.jpg scan_box=137,1002,363,1101 size=700x307
2026-12-03 15:29:56 UTC  CROP  P08 P08_c02.jpg scan_box=529,714,909,842 size=700x236
2026-12-03 15:29:56 UTC  CROP  P09 P09_c01.jpg scan_box=544,1329,782,1395 size=700x194
2026-12-03 15:29:56 UTC  CROP  P10 P10_c01.jpg scan_box=1156,1284,1531,1356 size=700x134
2026-12-03 15:29:56 UTC  CROP  P11 P11_c01.jpg scan_box=544,1365,777,1472 size=700x321
2026-12-03 15:29:57 UTC  CROP  P13 P13_c01.jpg scan_box=989,1477,1156,1552 size=700x314
2026-12-03 15:29:57 UTC  CROP  P14 P14_c01.jpg scan_box=273,1657,527,1788 size=700x361
2026-12-03 15:29:57 UTC  CROP  P16 P16_c01.jpg scan_box=952,1782,1028,1864 size=649x700
2026-12-03 15:29:57 UTC  CROP  P18 P18_c01.jpg scan_box=1417,1769,1616,1856 size=700x306
2026-12-03 15:30:54 UTC  READINGS  places=11 letters=11 seen_sha256=807b38972afe05e7a30894558b1d52bb84026f5a81a29e819b6c57b505206b62
2026-12-03 15:33:35 UTC  CROP  X02 X02_c01.jpg scan_box=270,1741,651,1836 size=700x175 on=G04
2026-12-03 15:34:59 UTC  APPLY  places=11 changed=6 page_sha256=8a120bec68cbe544870f1a617ca14aba6117036bd20785a7ad68da4e0d5844d4 answers_sha256=6c785d60d23c5ef747df078bd87c1389b47ab3d900be48091ce6c477178daaab unknown_commands=1
2026-12-03 15:34:59 UTC  DONE  all conditions hold
```
