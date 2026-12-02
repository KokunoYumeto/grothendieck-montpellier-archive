# How the run worked: Q134x2_11_134-2_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_11_134-2_038

Page: cote 134-2, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 6 |
| PAGE | 1 |
| PLAIN | 3 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 12 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:38:02 UTC  PLACES  places=22 pictures=8 his=4 placed_by_map=30
2026-12-02 12:40:03 UTC  CROP  P01 P01_c01.jpg scan_box=202,217,251,273 size=612x700
2026-12-02 12:40:04 UTC  CROP  P02 P02_c01.jpg scan_box=1360,439,1522,496 size=700x246
2026-12-02 12:40:05 UTC  CROP  P03 P03_c01.jpg scan_box=1361,698,1422,755 size=700x654
2026-12-02 12:40:05 UTC  CROP  P05 P05_c01.jpg scan_box=1155,792,1287,863 size=700x377
2026-12-02 12:40:06 UTC  CROP  P08 P08_c01.jpg scan_box=825,917,990,968 size=700x216
2026-12-02 12:40:06 UTC  CROP  P10 P10_c01.jpg scan_box=909,1050,994,1121 size=700x585
2026-12-02 12:40:07 UTC  CROP  P11 P11_c01.jpg scan_box=1060,1050,1151,1121 size=700x546
2026-12-02 12:40:08 UTC  CROP  P12 P12_c01.jpg scan_box=1175,1048,1669,1124 size=700x108
2026-12-02 12:40:08 UTC  CROP  P12 P12_c02.jpg scan_box=185,1094,676,1161 size=700x96
2026-12-02 12:40:09 UTC  CROP  P13 P13_c01.jpg scan_box=1608,1182,1670,1243 size=700x689
2026-12-02 12:40:10 UTC  CROP  P14 P14_c01.jpg scan_box=893,1466,955,1517 size=700x576
2026-12-02 12:40:11 UTC  CROP  P15 P15_c01.jpg scan_box=492,1540,614,1623 size=700x476
2026-12-02 12:40:11 UTC  CROP  P16 P16_c01.jpg scan_box=768,1567,892,1626 size=700x333
2026-12-02 12:40:12 UTC  CROP  P17 P17_c01.jpg scan_box=1353,1642,1650,1730 size=700x207
2026-12-02 12:40:12 UTC  CROP  P18 P18_c01.jpg scan_box=1457,1781,1584,1844 size=700x347
2026-12-02 12:40:13 UTC  CROP  P22 P22_c01.jpg scan_box=300,1962,657,2043 size=700x159
2026-12-02 12:40:14 UTC  CROP  P24 P24_c01.jpg scan_box=353,2077,540,2148 size=700x266
2026-12-02 12:40:14 UTC  CROP  P26 P26_c01.jpg scan_box=1105,2156,1188,2213 size=700x481
2026-12-02 12:40:15 UTC  CROP  P33 P33_c01.jpg scan_box=719,7,867,96 size=700x421 on=page.jpg
2026-12-02 12:42:04 UTC  CROP  P26 P26_c02.jpg scan_box=1112,2163,1247,2236 size=700x379
2026-12-02 12:42:04 UTC  CROP  X01 X01_c01.jpg scan_box=27,1633,196,1761 size=700x530 on=page.jpg
2026-12-02 12:42:49 UTC  READINGS  places=22 letters=42 seen_sha256=0f60c127652c8a5b748d966d7760ec0017f6ff0c1940a45624d6a62aa1103896
2026-12-02 12:44:51 UTC  CROP  P33 P33_c02.jpg scan_box=23,1629,200,1769 size=700x554 on=page.jpg
2026-12-02 12:44:51 UTC  CROP  P12 P12_c03.jpg scan_box=921,1106,1176,1149 size=700x118 on=G05
2026-12-02 12:44:51 UTC  CROP  X01 X01_c02.jpg scan_box=915,1058,995,1119 size=700x534 on=G05
2026-12-02 12:44:51 UTC  CROP  X02 X02_c01.jpg scan_box=1059,1058,1149,1119 size=700x474 on=G05
2026-12-02 12:46:48 UTC  APPLY  places=22 changed=8 page_sha256=cc206c2aa151eeea058fff9a64096a4c6fa829a801347942637eb01690058807 answers_sha256=988eca363ae7df31158fbc79c162f5cd61f8cefd2e62a9bf5217da53d977da4c unknown_commands=0
2026-12-02 12:46:49 UTC  DONE  all conditions hold
2026-12-02 12:54:58 UTC  APPLY  places=22 changed=8 page_sha256=f0da6a07d3d48ccf491f9cc6439c93e84b765a6b40edeb4941c8db75242da915 answers_sha256=988eca363ae7df31158fbc79c162f5cd61f8cefd2e62a9bf5217da53d977da4c unknown_commands=0
2026-12-02 12:54:58 UTC  DONE  all conditions hold
2026-12-02 12:57:36 UTC  DONE  all conditions hold
2026-12-02 13:05:23 UTC  DONE  all conditions hold
```
