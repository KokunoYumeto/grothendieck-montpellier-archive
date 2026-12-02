# How the run worked: Q93_24_93_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_24_93_077

Page: cote 93, scan 77. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: P24 (none (G03 x1.00)).

## The log

```
2026-12-02 08:57:25 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=39
2026-12-02 08:58:55 UTC  CROP  P01 P01_c01.jpg scan_box=181,13,305,67 size=700x305
2026-12-02 08:58:55 UTC  CROP  P02 P02_c01.jpg scan_box=299,13,530,68 size=700x167
2026-12-02 08:58:56 UTC  CROP  P04 P04_c01.jpg scan_box=1003,19,1090,69 size=700x402
2026-12-02 08:58:56 UTC  CROP  P05 P05_c01.jpg scan_box=177,109,265,190 size=700x644
2026-12-02 08:58:56 UTC  CROP  P06 P06_c01.jpg scan_box=304,175,574,287 size=700x290
2026-12-02 08:58:56 UTC  CROP  P06 P06_c02.jpg scan_box=972,142,1182,250 size=700x360
2026-12-02 08:58:56 UTC  CROP  P07 P07_c01.jpg scan_box=312,279,725,353 size=700x125
2026-12-02 08:58:56 UTC  CROP  P08 P08_c01.jpg scan_box=358,327,454,416 size=700x649
2026-12-02 08:58:56 UTC  CROP  P08 P08_c02.jpg scan_box=635,320,917,463 size=700x355
2026-12-02 08:58:57 UTC  CROP  P09 P09_c01.jpg scan_box=1010,445,1399,525 size=700x144
2026-12-02 08:58:57 UTC  CROP  P10 P10_c01.jpg scan_box=334,510,541,582 size=700x243
2026-12-02 08:58:57 UTC  CROP  P11 P11_c01.jpg scan_box=747,509,1148,603 size=700x164
2026-12-02 08:58:57 UTC  CROP  P13 P13_c01.jpg scan_box=227,663,829,744 size=700x94
2026-12-02 08:58:57 UTC  CROP  P14 P14_c01.jpg scan_box=906,648,1090,735 size=700x331
2026-12-02 08:58:58 UTC  CROP  P15 P15_c01.jpg scan_box=1125,654,1433,753 size=700x225
2026-12-02 08:58:58 UTC  CROP  P16 P16_c01.jpg scan_box=556,732,762,838 size=700x360
2026-12-02 08:58:58 UTC  CROP  P17 P17_c01.jpg scan_box=950,739,1392,824 size=700x135
2026-12-02 08:58:58 UTC  CROP  P18 P18_c01.jpg scan_box=471,824,652,898 size=700x286
2026-12-02 09:00:12 UTC  CROP  P20 P20_c01.jpg scan_box=387,936,976,1036 size=700x119
2026-12-02 09:00:13 UTC  CROP  P21 P21_c01.jpg scan_box=827,975,1289,1035 size=700x91
2026-12-02 09:00:13 UTC  CROP  P28 P28_c01.jpg scan_box=997,1420,1169,1564 size=700x586
2026-12-02 09:00:13 UTC  CROP  P28 P28_c02.jpg scan_box=429,1414,530,1507 size=700x645
2026-12-02 09:00:13 UTC  CROP  P30 P30_c01.jpg scan_box=285,1640,420,1708 size=700x353 on=G05
2026-12-02 09:00:13 UTC  CROP  P31 P31_c01.jpg scan_box=678,1589,1260,1688 size=700x119 on=G05
2026-12-02 09:00:13 UTC  CROP  P32 P32_c01.jpg scan_box=1155,1699,1366,1771 size=700x239
2026-12-02 09:00:14 UTC  CROP  P33 P33_c01.jpg scan_box=1008,1769,1337,1841 size=700x153
2026-12-02 09:00:14 UTC  CROP  P34 P34_c01.jpg scan_box=691,1822,819,1899 size=700x421
2026-12-02 09:00:14 UTC  CROP  P37 P37_c01.jpg scan_box=601,1957,1120,2052 size=700x128
2026-12-02 09:00:14 UTC  CROP  P38 P38_c01.jpg scan_box=1115,1964,1401,2041 size=700x188
2026-12-02 09:00:14 UTC  CROP  X01 X01_c01.jpg scan_box=525,890,615,958 size=700x529 on=G02
2026-12-02 09:00:14 UTC  CROP  X02 X02_c01.jpg scan_box=319,2056,415,2110 size=700x394 on=G06
2026-12-02 09:01:39 UTC  READINGS  places=27 letters=49 seen_sha256=a51ca4b144409df7ada6544c53e6798b5eb3abfaaa35077d56c785bfaf2a551e
2026-12-02 09:03:54 UTC  CROP  P20 P20_c02.jpg scan_box=551,922,724,1000 size=700x316
2026-12-02 09:05:47 UTC  APPLY  places=27 changed=22 page_sha256=18e7e88c708997870b0be85d32e9a116364d168f545f8f4d7f5ca75acb65b80b answers_sha256=68040a02a986b22115f41ca104334bf062a0ea08c8bbb85d0659ecee69747924 unknown_commands=0
2026-12-02 09:05:47 UTC  DONE  all conditions hold
2026-12-02 09:12:29 UTC  DONE  all conditions hold
```
