# How the run worked: Q161x3_03_161-3_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_03_161-3_018

Page: cote 161-3, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:17:14 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=39
2026-12-02 09:19:17 UTC  CROP  P01 P01_c01.jpg scan_box=892,17,943,68 size=700x700
2026-12-02 09:19:17 UTC  CROP  P02 P02_c01.jpg scan_box=473,43,537,102 size=700x645
2026-12-02 09:19:17 UTC  CROP  P03 P03_c01.jpg scan_box=966,61,1058,106 size=700x342
2026-12-02 09:19:18 UTC  CROP  P05 P05_c01.jpg scan_box=209,213,372,272 size=700x253
2026-12-02 09:19:18 UTC  CROP  P07 P07_c01.jpg scan_box=542,213,690,288 size=700x355
2026-12-02 09:19:18 UTC  CROP  P09 P09_c01.jpg scan_box=517,327,909,449 size=700x218
2026-12-02 09:19:18 UTC  CROP  P10 P10_c01.jpg scan_box=637,474,1084,605 size=700x205
2026-12-02 09:19:18 UTC  CROP  P10 P10_c02.jpg scan_box=1115,450,1687,654 size=700x250
2026-12-02 09:19:18 UTC  CROP  P11 P11_c01.jpg scan_box=1310,721,1511,875 size=700x536
2026-12-02 09:19:18 UTC  CROP  P12 P12_c01.jpg scan_box=341,612,687,688 size=700x154
2026-12-02 09:19:19 UTC  CROP  P14 P14_c01.jpg scan_box=191,783,398,841 size=700x196
2026-12-02 09:19:19 UTC  CROP  P16 P16_c01.jpg scan_box=427,846,1062,940 size=700x104
2026-12-02 09:19:19 UTC  CROP  P16 P16_c02.jpg scan_box=590,949,848,1059 size=700x298
2026-12-02 09:19:19 UTC  CROP  P17 P17_c01.jpg scan_box=1223,979,1581,1087 size=700x211
2026-12-02 09:19:19 UTC  CROP  P22 P22_c01.jpg scan_box=773,1354,885,1415 size=700x381
2026-12-02 09:19:19 UTC  CROP  P24 P24_c01.jpg scan_box=1551,1331,1631,1387 size=700x490
2026-12-02 09:19:19 UTC  CROP  P28 P28_c01.jpg scan_box=181,1491,500,1579 size=700x193
2026-12-02 09:19:20 UTC  CROP  P31 P31_c01.jpg scan_box=605,1647,991,1724 size=700x140
2026-12-02 09:19:20 UTC  CROP  P32 P32_c01.jpg scan_box=181,1707,411,1790 size=700x253
2026-12-02 09:19:20 UTC  CROP  P33 P33_c01.jpg scan_box=695,1813,1174,1885 size=700x105
2026-12-02 09:19:20 UTC  CROP  P33 P33_c02.jpg scan_box=1107,1861,1411,2073 size=700x488
2026-12-02 09:19:20 UTC  CROP  P33 P33_c03.jpg scan_box=841,1764,1390,1825 size=700x78
2026-12-02 09:19:20 UTC  CROP  P34 P34_c01.jpg scan_box=567,2030,860,2157 size=700x303
2026-12-02 09:19:21 UTC  CROP  P37 P37_c01.jpg scan_box=1496,2036,1668,2121 size=700x346
2026-12-02 09:19:21 UTC  CROP  P39 P39_c01.jpg scan_box=732,2133,881,2193 size=700x282
2026-12-02 09:20:49 UTC  READINGS  places=23 letters=45 seen_sha256=95c15501fa4995ce426e5a562ccf9dacd396da97dd3ed6cb9177e562a26ab2c2
2026-12-02 09:22:28 UTC  CROP  P10 P10_c03.jpg scan_box=866,511,1067,601 size=700x313
2026-12-02 09:22:28 UTC  CROP  P33 P33_c04.jpg scan_box=499,1816,663,1888 size=700x307
2026-12-02 09:22:28 UTC  CROP  P37 P37_c02.jpg scan_box=479,2046,575,2124 size=700x569 on=G07
2026-12-02 09:24:27 UTC  APPLY  places=23 changed=10 page_sha256=d0dd42559c6b15e73a93c1fa50b5ca6abe01974cb4fad27994accbbe4709eba9 answers_sha256=99ce3bc585873803aa5c62bcf4419a9d84636b03db973b4711af69995504990a unknown_commands=0
2026-12-02 09:24:27 UTC  DONE  all conditions hold
2026-12-02 09:44:50 UTC  DONE  all conditions hold
2026-12-02 09:49:51 UTC  DONE  all conditions hold
```
