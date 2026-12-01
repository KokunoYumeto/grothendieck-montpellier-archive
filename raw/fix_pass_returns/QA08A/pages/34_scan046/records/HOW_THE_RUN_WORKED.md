# How the run worked: QA08A_34_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA08A_34_046

Page: cote 34, scan 46. Written by tools/done.py from out/progress.log, 2026-12-01 13:02:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 10 |
| SKELETON | 6 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 20 |
| medium | 11 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 12:30:12 UTC  PLACES  places=31 pictures=7 his=0 placed_by_map=0
2026-12-01 12:30:36 UTC  CROP  P04 P04_c01.jpg scan_box=383,273,532,340 size=700x315
2026-12-01 12:30:37 UTC  CROP  P05 P05_c01.jpg scan_box=711,355,822,425 size=700x441
2026-12-01 12:30:37 UTC  CROP  P07 P07_c01.jpg scan_box=817,451,1063,524 size=700x208
2026-12-01 12:30:38 UTC  CROP  P09 P09_c01.jpg scan_box=622,728,846,794 size=700x206
2026-12-01 12:30:39 UTC  CROP  P09 P09_c02.jpg scan_box=852,715,983,783 size=700x363
2026-12-01 12:30:39 UTC  CROP  P10 P10_c01.jpg scan_box=1205,709,1290,764 size=700x453
2026-12-01 12:30:40 UTC  CROP  P13 P13_c01.jpg scan_box=729,881,880,924 size=700x199
2026-12-01 12:30:47 UTC  CROP  P15 P15_c01.jpg scan_box=592,983,895,1065 size=700x189 on=G03
2026-12-01 12:30:49 UTC  CROP  P15 P15_c02.jpg scan_box=892,955,1142,1073 size=700x330 on=G03
2026-12-01 12:30:50 UTC  CROP  P15 P15_c03.jpg scan_box=1139,973,1472,1094 size=700x254 on=G03
2026-12-01 12:30:51 UTC  CROP  P16 P16_c01.jpg scan_box=405,1106,480,1180 size=700x691 on=G04
2026-12-01 12:30:52 UTC  CROP  P17 P17_c01.jpg scan_box=255,1207,469,1289 size=700x268 on=G05
2026-12-01 12:30:53 UTC  CROP  P19 P19_c01.jpg scan_box=720,1185,811,1221 size=700x277 on=G05
2026-12-01 12:31:02 UTC  CROP  P21 P21_c01.jpg scan_box=263,1488,444,1561 size=700x282
2026-12-01 12:31:03 UTC  CROP  P22 P22_c01.jpg scan_box=267,1571,540,1659 size=700x226
2026-12-01 12:31:04 UTC  CROP  P24 P24_c01.jpg scan_box=709,1653,1057,1744 size=700x183
2026-12-01 12:31:05 UTC  CROP  P25 P25_c01.jpg scan_box=649,1735,917,1823 size=700x230 on=G06
2026-12-01 12:31:07 UTC  CROP  P27 P27_c01.jpg scan_box=1434,1788,1554,1862 size=700x432
2026-12-01 12:31:08 UTC  CROP  P30 P30_c01.jpg scan_box=549,1973,897,2078 size=700x211 on=G07
2026-12-01 12:31:10 UTC  CROP  P30 P30_c02.jpg scan_box=899,1973,1190,2052 size=700x190 on=G07
2026-12-01 12:31:20 UTC  CROP  P30 P30_c03.jpg scan_box=1215,1973,1491,2039 size=700x167 on=G07
2026-12-01 12:31:21 UTC  CROP  P30 P30_c04.jpg scan_box=1396,1949,1678,2052 size=700x256 on=page.jpg
2026-12-01 12:31:22 UTC  CROP  P31 P31_c01.jpg scan_box=328,2064,618,2128 size=700x154
2026-12-01 12:31:23 UTC  CROP  P14 P14_c01.jpg scan_box=1185,798,1287,876 size=700x535 on=G02
2026-12-01 12:31:24 UTC  CROP  P25 P25_c02.jpg scan_box=254,1762,1438,1865 size=700x61 on=page.jpg
2026-12-01 12:31:25 UTC  CROP  P17 P17_c02.jpg scan_box=398,1217,467,1254 size=700x375 on=G05
2026-12-01 12:32:08 UTC  READINGS  places=31 letters=54 seen_sha256=4ce6b0cddad68ada0ec88a072ba13d8ee624df8e93ec94e0eeee411e8e50856f
2026-12-01 12:32:18 UTC  CROP  P20 P20_c01.jpg scan_box=1410,1271,1598,1328 size=700x212
2026-12-01 12:32:19 UTC  CROP  P20 P20_c02.jpg scan_box=255,1380,507,1464 size=700x233
2026-12-01 12:32:20 UTC  CROP  P12 P12_c01.jpg scan_box=1316,752,1653,803 size=700x106
2026-12-01 12:32:21 UTC  CROP  P03 P03_c01.jpg scan_box=1381,170,1636,276 size=700x291
2026-12-01 12:32:22 UTC  CROP  P30 P30_c05.jpg scan_box=682,1975,804,2045 size=700x402 on=G07
2026-12-01 12:32:23 UTC  CROP  P25 P25_c03.jpg scan_box=383,1788,804,1843 size=700x91 on=G06
2026-12-01 12:33:28 UTC  APPLY  places=31 changed=7 page_sha256=504f9952a9403d0ec4613dbfde5421d537112fcf7668c02b33f3a089d195ca56 answers_sha256=2f7b3747b33d131fbf2016340d3c9586f3febd45273cbf2fe4a6f37a0cd67390 unknown_commands=0
2026-12-01 12:33:50 UTC  DONE  all conditions hold
2026-12-01 13:02:59 UTC  DONE  all conditions hold
```
