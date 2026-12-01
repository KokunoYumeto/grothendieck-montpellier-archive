# How the run worked: FIXS17_34_145

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS17_34_145

Page: cote 34, scan 145. Written by tools/done.py from out/progress.log, 2026-12-01 15:07:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 8 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:59:16 UTC  PLACES  places=43 pictures=6 his=0 placed_by_map=0
2026-12-01 11:00:08 UTC  CROP  P02 P02_c01.jpg scan_box=254,128,626,179 size=700x96
2026-12-01 11:00:10 UTC  CROP  P03 P03_c01.jpg scan_box=641,211,877,429 size=700x647
2026-12-01 11:00:13 UTC  CROP  P03 P03_c02.jpg scan_box=878,209,1063,432 size=581x700
2026-12-01 11:00:17 UTC  CROP  P05 P05_c01.jpg scan_box=576,494,1032,575 size=700x124
2026-12-01 11:00:21 UTC  CROP  P11 P11_c01.jpg scan_box=547,701,925,804 size=700x191
2026-12-01 11:00:28 UTC  CROP  P14 P14_c01.jpg scan_box=1122,763,1185,812 size=700x544
2026-12-01 11:00:34 UTC  CROP  P16 P16_c01.jpg scan_box=1443,689,1658,802 size=700x368
2026-12-01 11:00:37 UTC  CROP  P18 P18_c01.jpg scan_box=904,822,1027,918 size=700x546
2026-12-01 11:00:43 UTC  CROP  P19 P19_c01.jpg scan_box=1097,844,1333,914 size=700x208
2026-12-01 11:00:47 UTC  CROP  P20 P20_c01.jpg scan_box=396,919,801,1015 size=700x166
2026-12-01 11:00:51 UTC  CROP  P21 P21_c01.jpg scan_box=605,903,1105,1026 size=700x172
2026-12-01 11:00:54 UTC  CROP  P23 P23_c01.jpg scan_box=327,1146,414,1212 size=700x531
2026-12-01 11:00:57 UTC  CROP  P26 P26_c01.jpg scan_box=521,1416,661,1469 size=700x265
2026-12-01 11:01:00 UTC  CROP  P27 P27_c01.jpg scan_box=621,1373,969,1463 size=700x181
2026-12-01 11:01:04 UTC  CROP  P27 P27_c02.jpg scan_box=911,1357,1229,1458 size=700x222
2026-12-01 11:01:12 UTC  CROP  P30 P30_c01.jpg scan_box=926,1530,1213,1616 size=700x210
2026-12-01 11:01:25 UTC  CROP  P31 P31_c01.jpg scan_box=1451,1536,1658,1606 size=700x237
2026-12-01 11:01:32 UTC  CROP  P32 P32_c01.jpg scan_box=1177,1566,1348,1685 size=700x487
2026-12-01 11:01:44 UTC  CROP  P34 P34_c01.jpg scan_box=446,1682,708,1755 size=700x195
2026-12-01 11:01:57 UTC  CROP  P36 P36_c01.jpg scan_box=848,1705,1012,1761 size=700x239
2026-12-01 11:02:08 UTC  CROP  P43 P43_c01.jpg scan_box=45,561,1412,1306 size=700x381
2026-12-01 11:04:33 UTC  CROP  P34 P34_c02.jpg scan_box=449,1698,555,1756 size=700x383
2026-12-01 11:04:34 UTC  CROP  P43 P43_c02.jpg scan_box=13,1623,387,1762 size=700x260 on=G06
2026-12-01 11:04:34 UTC  CROP  P43 P43_c03.jpg scan_box=14,1741,392,1836 size=700x176 on=G06
2026-12-01 11:04:34 UTC  CROP  P39 P39_c01.jpg scan_box=1051,1855,1262,1945 size=700x299
2026-12-01 11:04:35 UTC  CROP  P08 P08_c01.jpg scan_box=296,651,360,721 size=640x700
2026-12-01 11:04:35 UTC  CROP  P09 P09_c01.jpg scan_box=477,642,550,718 size=672x700
2026-12-01 11:04:35 UTC  CROP  P10 P10_c01.jpg scan_box=659,638,739,725 size=644x700
2026-12-01 11:06:20 UTC  READINGS  places=43 letters=68 seen_sha256=dda8f521624b595c6d700b4df3b690c693115b3ee2edc7142e44634303973809
2026-12-01 11:07:06 UTC  CROP  P08 P08_c02.jpg scan_box=290,691,361,765 size=672x700
2026-12-01 11:07:06 UTC  CROP  P09 P09_c02.jpg scan_box=480,692,554,781 size=582x700
2026-12-01 11:07:06 UTC  CROP  P10 P10_c02.jpg scan_box=649,671,744,778 size=621x700
2026-12-01 11:07:06 UTC  CROP  P17 P17_c01.jpg scan_box=581,856,917,937 size=700x169
2026-12-01 11:07:06 UTC  CROP  P38 P38_c01.jpg scan_box=995,1793,1330,1866 size=700x153
2026-12-01 11:07:06 UTC  CROP  P43 P43_c04.jpg scan_box=174,1731,375,1783 size=700x181 on=G06
2026-12-01 11:07:06 UTC  CROP  P43 P43_c05.jpg scan_box=67,1703,119,1750 size=700x633 on=G06
2026-12-01 11:07:06 UTC  CROP  P05 P05_c02.jpg scan_box=837,499,1026,568 size=700x256
2026-12-01 11:08:07 UTC  CROP  P38 P38_c02.jpg scan_box=1188,1796,1416,1865 size=700x212
2026-12-01 11:09:39 UTC  APPLY  places=43 changed=9 page_sha256=f001c8f03ab4d34ad84b60dea38b354eb0840d6fde1e07f2bf45f120d986ac31 answers_sha256=6f20761fefce5b9aa64e088b359c00978df41fb0776398f7b94836a793f6924e unknown_commands=0
2026-12-01 15:07:24 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=12
2026-12-01 15:07:35 UTC  READINGS  places=12 letters=21 seen_sha256=369d47e7110154fb779adc5fb06fd38587708584c5d35378aab8bcac32c9633c
2026-12-01 15:07:35 UTC  APPLY  places=12 changed=3 page_sha256=576ed23f369ac9792c5a56ddc9d082fe2f38a4f5f42304cf14b5d7c3c4ae6f47 answers_sha256=4b2fcac74c335c2b87ef2a5dafd18a087021f0b1f8d4de7e25cbb0ac55e1db37 unknown_commands=0
2026-12-01 15:07:47 UTC  DONE  all conditions hold
```
