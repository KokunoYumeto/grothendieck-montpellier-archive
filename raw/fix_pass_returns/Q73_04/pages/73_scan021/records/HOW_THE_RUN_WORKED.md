# How the run worked: Q73_04_73_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_04_73_021

Page: cote 73, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 42 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

42 places listed.

| by choice | places |
|---|---|
| a letter | 33 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| PLAIN | 8 |
| SENSE | 1 |
| STROKE | 23 |

| confidence | places |
|---|---|
| high | 32 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 32 |
| kept, without a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:56:26 UTC  PLACES  places=42 pictures=6 his=0 placed_by_map=6
2026-12-02 08:58:25 UTC  CROP  P01 P01_c01.jpg scan_box=157,102,490,194 size=700x193
2026-12-02 08:58:25 UTC  CROP  P01 P01_c02.jpg scan_box=193,267,635,447 size=700x285
2026-12-02 08:58:25 UTC  CROP  P02 P02_c01.jpg scan_box=172,604,241,646 size=700x426
2026-12-02 08:58:26 UTC  CROP  P03 P03_c01.jpg scan_box=248,672,305,713 size=700x504
2026-12-02 08:58:26 UTC  CROP  P04 P04_c01.jpg scan_box=354,650,418,699 size=700x536
2026-12-02 08:58:26 UTC  CROP  P05 P05_c01.jpg scan_box=436,533,505,581 size=700x487
2026-12-02 08:58:26 UTC  CROP  P06 P06_c01.jpg scan_box=399,440,455,483 size=700x538
2026-12-02 08:58:26 UTC  CROP  P07 P07_c01.jpg scan_box=199,639,254,690 size=700x649
2026-12-02 08:58:26 UTC  CROP  P08 P08_c01.jpg scan_box=127,659,261,731 size=700x376
2026-12-02 08:58:27 UTC  CROP  P09 P09_c01.jpg scan_box=244,728,386,791 size=700x311
2026-12-02 08:58:27 UTC  CROP  P10 P10_c01.jpg scan_box=305,668,363,715 size=700x567
2026-12-02 08:58:27 UTC  CROP  P11 P11_c01.jpg scan_box=403,703,500,758 size=700x397
2026-12-02 08:58:27 UTC  CROP  P12 P12_c01.jpg scan_box=466,616,572,664 size=700x317
2026-12-02 08:58:27 UTC  CROP  P14 P14_c01.jpg scan_box=466,618,567,665 size=700x326
2026-12-02 08:58:27 UTC  CROP  P15 P15_c01.jpg scan_box=508,537,610,588 size=700x350
2026-12-02 08:58:27 UTC  CROP  P16 P16_c01.jpg scan_box=471,452,567,515 size=700x459
2026-12-02 08:58:55 UTC  CROP  P17 P17_c01.jpg scan_box=148,834,474,911 size=700x165
2026-12-02 08:58:55 UTC  CROP  P19 P19_c01.jpg scan_box=193,1332,248,1370 size=700x484 on=G03
2026-12-02 08:58:55 UTC  CROP  P20 P20_c01.jpg scan_box=141,1329,191,1375 size=700x644 on=G03
2026-12-02 08:58:55 UTC  CROP  P21 P21_c01.jpg scan_box=294,1271,357,1317 size=700x511 on=G03
2026-12-02 08:58:55 UTC  CROP  P22 P22_c01.jpg scan_box=305,1146,379,1197 size=700x482 on=G03
2026-12-02 08:58:56 UTC  CROP  P23 P23_c01.jpg scan_box=159,1140,218,1199 size=700x700 on=G03
2026-12-02 08:58:56 UTC  CROP  P24 P24_c01.jpg scan_box=795,1125,990,1211 size=700x309
2026-12-02 08:58:56 UTC  CROP  P25 P25_c01.jpg scan_box=500,1404,1146,1502 size=700x106
2026-12-02 08:58:56 UTC  CROP  P25 P25_c02.jpg scan_box=812,1515,1305,1633 size=700x168
2026-12-02 08:58:56 UTC  CROP  P26 P26_c01.jpg scan_box=34,1818,107,1872 size=700x518
2026-12-02 08:58:56 UTC  CROP  P27 P27_c01.jpg scan_box=133,1960,190,2011 size=700x626
2026-12-02 08:58:57 UTC  CROP  P28 P28_c01.jpg scan_box=227,1952,272,1998 size=685x700
2026-12-02 08:58:57 UTC  CROP  P29 P29_c01.jpg scan_box=275,1819,342,1875 size=700x585
2026-12-02 08:58:57 UTC  CROP  P30 P30_c01.jpg scan_box=236,1708,293,1762 size=700x663
2026-12-02 08:58:57 UTC  CROP  P31 P31_c01.jpg scan_box=657,1771,887,1825 size=700x164
2026-12-02 08:58:57 UTC  CROP  P31 P31_c02.jpg scan_box=891,1890,1599,2029 size=700x137
2026-12-02 08:58:57 UTC  CROP  P36 P36_c01.jpg scan_box=126,2012,323,2132 size=700x426 on=G05
2026-12-02 08:58:58 UTC  CROP  P37 P37_c01.jpg scan_box=424,2264,479,2305 size=700x522
2026-12-02 08:58:58 UTC  CROP  P38 P38_c01.jpg scan_box=536,2164,595,2214 size=700x593 on=G05
2026-12-02 08:58:58 UTC  CROP  P39 P39_c01.jpg scan_box=519,2061,583,2101 size=700x438 on=G05
2026-12-02 08:58:58 UTC  CROP  P40 P40_c01.jpg scan_box=462,2122,523,2169 size=700x539 on=G05
2026-12-02 08:59:53 UTC  CROP  P31 P31_c03.jpg scan_box=1296,1855,1628,1987 size=700x278 on=page.jpg
2026-12-02 08:59:53 UTC  CROP  P31 P31_c04.jpg scan_box=890,1686,1520,1781 size=700x106
2026-12-02 08:59:53 UTC  CROP  P13 P13_c01.jpg scan_box=398,704,496,753 size=700x350
2026-12-02 08:59:53 UTC  CROP  P24 P24_c02.jpg scan_box=490,1142,635,1265 size=700x594
2026-12-02 09:00:30 UTC  CROP  P31 P31_c05.jpg scan_box=710,1691,840,1761 size=700x377
2026-12-02 09:01:21 UTC  READINGS  places=42 letters=84 seen_sha256=2580045653d776619d8527ac90b22877aa39369e3ce80014866f8e4ec1a2be01
2026-12-02 09:02:17 UTC  CROP  P09 P09_c02.jpg scan_box=308,668,365,717 size=700x602
2026-12-02 09:02:17 UTC  CROP  P11 P11_c02.jpg scan_box=247,731,322,787 size=700x523
2026-12-02 09:02:17 UTC  CROP  P12 P12_c02.jpg scan_box=405,701,500,758 size=700x420
2026-12-02 09:02:17 UTC  CROP  P31 P31_c06.jpg scan_box=938,1965,1049,2032 size=700x423
2026-12-02 09:04:38 UTC  APPLY  places=42 changed=5 page_sha256=79719d882e0f21baba956fda9f006658c3002067ee2291f4218633ca9a1edd73 answers_sha256=4b4efdf980dfec1e7ea8f8fea25762832ff9f3152fb4f33d8cb354f07ae07515 unknown_commands=0
2026-12-02 09:04:38 UTC  DONE-NOT-YET  1 missing
2026-12-02 09:05:18 UTC  APPLY  places=42 changed=3 page_sha256=07bc6bf82fd0153aa711a584922ad94ae9e7abf9ab108ae0b1cb5a7c1799f749 answers_sha256=ceea0bea79606029e205af92a2fa6c432745f2f168bd9bc188ac6d4878b8d788 unknown_commands=0
2026-12-02 09:05:18 UTC  DONE  all conditions hold
2026-12-02 09:34:22 UTC  DONE  all conditions hold
```
