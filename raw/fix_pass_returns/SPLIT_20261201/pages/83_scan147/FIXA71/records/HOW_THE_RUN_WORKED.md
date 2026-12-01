# How the run worked: FIXA71_83_147

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA71_83_147

Page: cote 83, scan 147. Written by tools/done.py from out/progress.log, 2026-12-01 15:31:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:13:52 UTC  PLACES  places=19 pictures=9 his=0 placed_by_map=18
2026-12-01 15:14:21 UTC  CROP  P01 P01_c01.jpg scan_box=535,69,757,159 size=700x284
2026-12-01 15:14:22 UTC  CROP  P01 P01_c02.jpg scan_box=824,63,1188,135 size=700x138
2026-12-01 15:14:22 UTC  CROP  P02 P02_c01.jpg scan_box=451,154,878,271 size=700x192
2026-12-01 15:14:22 UTC  CROP  P05 P05_c01.jpg scan_box=635,441,692,526 size=469x700
2026-12-01 15:14:22 UTC  CROP  P06 P06_c01.jpg scan_box=694,451,930,540 size=700x264
2026-12-01 15:14:27 UTC  CROP  P07 P07_c01.jpg scan_box=969,435,1474,518 size=700x115
2026-12-01 15:14:28 UTC  CROP  P08 P08_c01.jpg scan_box=260,693,364,767 size=700x498
2026-12-01 15:14:29 UTC  CROP  P09 P09_c01.jpg scan_box=811,665,1205,749 size=700x149
2026-12-01 15:14:30 UTC  CROP  P10 P10_c01.jpg scan_box=694,760,887,837 size=700x279
2026-12-01 15:14:30 UTC  CROP  P11 P11_c01.jpg scan_box=583,872,990,959 size=700x150
2026-12-01 15:14:32 UTC  CROP  P12 P12_c01.jpg scan_box=1105,897,1196,1002 size=607x700
2026-12-01 15:14:32 UTC  CROP  P13 P13_c01.jpg scan_box=594,1078,855,1177 size=700x266
2026-12-01 15:14:32 UTC  CROP  P13 P13_c02.jpg scan_box=872,1055,1132,1146 size=700x245
2026-12-01 15:14:33 UTC  CROP  P16 P16_c01.jpg scan_box=519,1510,793,1640 size=700x332
2026-12-01 15:14:33 UTC  CROP  P18 P18_c01.jpg scan_box=707,1676,1219,1786 size=700x150
2026-12-01 15:14:34 UTC  CROP  P18 P18_c02.jpg scan_box=1372,1643,1658,1741 size=700x240
2026-12-01 15:14:34 UTC  CROP  P19 P19_c01.jpg scan_box=1459,1747,1657,1834 size=700x308
2026-12-01 15:14:34 UTC  CROP  P20 P20_c01.jpg scan_box=655,1934,1208,2043 size=700x138
2026-12-01 15:14:35 UTC  CROP  P20 P20_c02.jpg scan_box=1249,1891,1511,1990 size=700x265
2026-12-01 15:14:35 UTC  CROP  P22 P22_c01.jpg scan_box=839,2052,1142,2129 size=700x178
2026-12-01 15:14:35 UTC  CROP  P23 P23_c01.jpg scan_box=1145,2016,1346,2115 size=700x345
2026-12-01 15:14:36 UTC  CROP  P24 P24_c01.jpg scan_box=554,2273,952,2346 size=700x128
2026-12-01 15:17:30 UTC  CROP  P26 P26_c01.jpg scan_box=1136,590,1667,961 size=700x489 on=page.jpg
2026-12-01 15:17:31 UTC  CROP  P26 P26_c02.jpg scan_box=1036,873,1667,1236 size=700x403 on=page.jpg
2026-12-01 15:17:31 UTC  CROP  P26 P26_c03.jpg scan_box=1144,1160,1671,1339 size=700x238 on=page.jpg
2026-12-01 15:17:32 UTC  CROP  P12 P12_c02.jpg scan_box=15,938,382,1162 size=700x427 on=G05
2026-12-01 15:17:33 UTC  CROP  P11 P11_c02.jpg scan_box=915,894,1132,1008 size=700x368 on=G05
2026-12-01 15:18:22 UTC  READINGS  places=19 letters=31 seen_sha256=d71909c0121fb2092c9b27482e2e90cdea4cbc1a52f87dc11e6ffc90c625ac27
2026-12-01 15:18:54 UTC  CROP  P02 P02_c02.jpg scan_box=453,159,609,254 size=700x426 on=G02
2026-12-01 15:18:55 UTC  CROP  P18 P18_c03.jpg scan_box=953,1677,1101,1772 size=700x449
2026-12-01 15:18:55 UTC  CROP  P20 P20_c03.jpg scan_box=1031,1926,1202,2034 size=700x442
2026-12-01 15:18:56 UTC  CROP  P26 P26_c04.jpg scan_box=1336,757,1655,965 size=700x456 on=page.jpg
2026-12-01 15:18:56 UTC  CROP  P26 P26_c05.jpg scan_box=1415,1072,1675,1232 size=700x431 on=page.jpg
2026-12-01 15:20:37 UTC  APPLY  places=19 changed=6 page_sha256=15121f9739192d8774bc94ab19ebc1bfd147ed683ad0667ff6a2e550ca8d9ed9 answers_sha256=aaa10da2a698d16f10a2bf87de0ef32f0a5c8db006b5d5ee08b79eb9a25f82cf unknown_commands=0
2026-12-01 15:20:37 UTC  DONE  all conditions hold
2026-12-01 15:31:39 UTC  DONE  all conditions hold
```
