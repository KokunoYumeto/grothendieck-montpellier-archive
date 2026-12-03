# How the run worked: Q64_20_64_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_20_64_053

Page: cote 64, scan 53. Written by tools/done.py from out/progress.log, 2026-12-03 15:06:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 13 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:53:43 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=41
2026-12-03 14:56:13 UTC  CROP  P01 P01_c01.jpg scan_box=692,44,1002,136 size=700x208
2026-12-03 14:56:13 UTC  CROP  P03 P03_c01.jpg scan_box=686,134,742,214 size=490x700
2026-12-03 14:56:13 UTC  CROP  P04 P04_c01.jpg scan_box=1414,79,1670,219 size=700x383 on=page.jpg
2026-12-03 14:56:14 UTC  CROP  P05 P05_c01.jpg scan_box=1160,202,1271,346 size=540x700
2026-12-03 14:56:14 UTC  CROP  P07 P07_c01.jpg scan_box=1243,346,1441,435 size=700x315
2026-12-03 14:56:14 UTC  CROP  P08 P08_c01.jpg scan_box=309,469,365,542 size=537x700
2026-12-03 14:56:14 UTC  CROP  P09 P09_c01.jpg scan_box=684,436,886,544 size=700x374
2026-12-03 14:56:15 UTC  CROP  P10 P10_c01.jpg scan_box=1202,449,1495,548 size=700x237
2026-12-03 14:56:15 UTC  CROP  P12 P12_c01.jpg scan_box=1212,568,1282,608 size=700x400
2026-12-03 14:56:15 UTC  CROP  P15 P15_c01.jpg scan_box=625,727,890,781 size=700x143
2026-12-03 14:56:15 UTC  CROP  P16 P16_c01.jpg scan_box=1207,708,1346,764 size=700x282
2026-12-03 14:56:16 UTC  CROP  P17 P17_c01.jpg scan_box=926,1058,1651,1166 size=700x104
2026-12-03 14:56:16 UTC  CROP  P19 P19_c01.jpg scan_box=451,1308,619,1444 size=700x567
2026-12-03 14:56:16 UTC  CROP  P20 P20_c01.jpg scan_box=1452,1405,1651,1532 size=700x447
2026-12-03 14:56:16 UTC  CROP  P22 P22_c01.jpg scan_box=429,1622,630,1736 size=700x397
2026-12-03 14:56:16 UTC  CROP  P24 P24_c01.jpg scan_box=605,1592,934,1686 size=700x200 on=G04
2026-12-03 14:56:17 UTC  CROP  P25 P25_c01.jpg scan_box=228,1636,896,1716 size=700x84 on=G04
2026-12-03 14:56:17 UTC  CROP  P27 P27_c01.jpg scan_box=848,1637,1037,1763 size=700x467 on=G04
2026-12-03 14:56:46 UTC  CROP  P25 P25_c02.jpg scan_box=859,1576,1162,1699 size=700x284 on=G04
2026-12-03 14:56:46 UTC  CROP  P28 P28_c01.jpg scan_box=783,1784,928,1864 size=700x386 on=G04
2026-12-03 14:56:46 UTC  CROP  P29 P29_c01.jpg scan_box=275,1928,459,2032 size=700x396 on=G04
2026-12-03 14:56:46 UTC  CROP  P30 P30_c01.jpg scan_box=683,1842,1311,1975 size=700x148 on=G04
2026-12-03 14:56:47 UTC  CROP  P31 P31_c01.jpg scan_box=293,2106,399,2187 size=700x535
2026-12-03 14:56:47 UTC  CROP  P32 P32_c01.jpg scan_box=1436,1978,1579,2080 size=700x499 on=G04
2026-12-03 14:56:47 UTC  CROP  P33 P33_c01.jpg scan_box=304,2142,605,2258 size=700x270
2026-12-03 14:56:47 UTC  CROP  P35 P35_c01.jpg scan_box=619,2205,941,2278 size=700x159
2026-12-03 14:56:47 UTC  CROP  P38 P38_c01.jpg scan_box=674,2254,749,2314 size=700x560
2026-12-03 14:56:47 UTC  CROP  P40 P40_c01.jpg scan_box=806,2293,1013,2346 size=700x179
2026-12-03 14:56:48 UTC  CROP  P41 P41_c01.jpg scan_box=1197,2266,1336,2332 size=700x332
2026-12-03 14:56:48 UTC  CROP  P42 P42_c01.jpg scan_box=11,1035,259,1656 size=280x700 on=page.jpg
2026-12-03 14:56:48 UTC  CROP  P42 P42_c02.jpg scan_box=11,1632,307,2254 size=333x700 on=page.jpg
2026-12-03 14:56:48 UTC  CROP  P43 P43_c01.jpg scan_box=15,226,375,418 size=700x373 on=page.jpg
2026-12-03 14:56:48 UTC  CROP  P44 P44_c01.jpg scan_box=1311,1206,1619,1384 size=700x405 on=G03
2026-12-03 14:56:49 UTC  CROP  P45 P45_c01.jpg scan_box=1234,1306,1639,1497 size=700x330 on=G03
2026-12-03 14:57:33 UTC  CROP  P02 P02_c01.jpg scan_box=297,129,533,197 size=700x202
2026-12-03 14:57:33 UTC  CROP  X01 X01_c01.jpg scan_box=284,1138,913,1250 size=700x125 on=G03
2026-12-03 14:57:33 UTC  CROP  X02 X02_c01.jpg scan_box=751,2042,1047,2131 size=700x210 on=G04
2026-12-03 14:57:33 UTC  CROP  P42 P42_c03.jpg scan_box=11,1039,215,1397 size=399x700 on=page.jpg
2026-12-03 14:58:58 UTC  READINGS  places=34 letters=67 seen_sha256=dd5d699e04f28704eef1ffcfe9d4c2410a608cab8cf68cf9a1fe587c292ec243
2026-12-03 15:00:35 UTC  CROP  P42 P42_c04.jpg scan_box=1179,1202,1638,1449 size=700x377 on=page.jpg
2026-12-03 15:00:35 UTC  CROP  P44 P44_c02.jpg scan_box=11,1544,120,1839 size=259x700 on=page.jpg
2026-12-03 15:00:35 UTC  CROP  P45 P45_c02.jpg scan_box=163,1851,335,2230 size=318x700 on=page.jpg
2026-12-03 15:00:35 UTC  CROP  P45 P45_c03.jpg scan_box=143,1504,339,1899 size=347x700 on=page.jpg
2026-12-03 15:06:10 UTC  APPLY  places=34 changed=19 page_sha256=3749f38c778838e65e3ef2a7a6aa858f6fd80fc383f513a69a872109ecb825ac answers_sha256=c93bc5e715493970a2353601a059391286218e2112ee5b3e4a02dc2aee1abe16 unknown_commands=0
2026-12-03 15:06:31 UTC  APPLY  places=34 changed=18 page_sha256=01ea3beba21c553771edf1abdc870566fbc230fa366eb8ce6931164bbbeecac1 answers_sha256=76806fff770e377820642b2f6ea2f8ac6e29ccbd79d8aab5692579252e015759 unknown_commands=0
2026-12-03 15:06:31 UTC  DONE  all conditions hold
```
